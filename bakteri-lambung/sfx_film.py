# python3 sfx_film.py -> out/film_sfx.wav. The doctor who drank bacteria, 1568 frames at 30 per second. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action
import sys; sys.path.insert(0, "tools"); from foley import Foley
N = 1568; F = Foley(N); P = F.play; F.space("262659", "262660", wet=-20)
def plung(f, db=-15, **o): P("137028", f, hit=.41, a=.38, b=.80, db=db, near=.8, wide=.3, **o)      # a lump falls into liquid
def teguk(f, n=0, db=-13, **o): h, a, b = [(3.45, 3.30, 3.80), (6.02, 5.90, 6.35)][n]; P("383742", f, hit=h, a=a, b=b, db=db, near=.8, **o)
def tikus(f, n, db=-16, **o): a, b = [(.08, .20), (.24, .47), (.69, .98), (.54, .66), (1.02, 1.18)][n]; P("288941", f, a=a, b=b, db=db, near=.3, **o)
def babi(f, n, db=-15, **o): a, b = [(6.15, 6.75), (10.35, 10.9), (12.95, 13.35), (15.05, 15.7)][n]; P("130783", f, a=a, b=b, db=db, near=.3, shelf=4, **o)
def lecet(f, db=-15, rate=1., **o): P("148972", f, hit=.19, a=.14, b=.5, db=db, near=.8, rate=rate, **o)      # wet flesh
# ---- operating room: the hose in the belly, the lump into the glass
for a, b in ((0, 350), (445, 529), (579, 631), (1203, 1478), (1553, N)): F.bed("219247", a, b, 1.0, 5.0, db=-50)
lecet(6, -20, pan=.3); P("138073", 27.5, hit=6.95, a=6.80, b=7.35, db=-20, near=.9, pan=.3); P("167454", 49, a=1.0, b=1.65, db=-20, near=.8, pan=.2, fin=.06)
P("330247", 83, a=.62, b=1.06, db=-18, near=.8, pan=(.2, .4), fin=.06); lecet(99.5, -18, .85, wide=.4, pan=.3)
plung(136, -18); P("386425", 149, a=2.0, b=2.65, db=-22, near=1, pan=(-.3, .2), fin=.08, fout=.15); P("180148", 152, a=1.05, b=2.2, db=-19, near=.3, pan=-.6, fin=.15, fout=.3)
teguk(185, 0, -7, shelf=4, pan=-.1); teguk(195.5, 1, -8, shelf=4, pan=-.1)
P("423959", 201, a=1.0, b=1.8, db=-20, near=.8, wide=.6)                                               # down into the glass
# ---- nobody believes him: a palm on his forehead, the thermometer against his teeth; the chief knocks him away, the sore, the files, the acid
P("262659", 236, hit=.011, a=0, b=.2, db=-22, near=.6, rate=.82, pan=-.2); P("377046", 252, hit=1.02, a=1.0, b=1.14, db=-20, near=.9, pan=.2)
P("346694", 292, hit=.55, a=.5, b=.9, db=-6, pan=-.2, shelf=9); lecet(326, -20)
P("146977", 356, hit=.165, a=.13, b=.6, db=-7, shelf=5); P("180005", 358, hit=.42, a=.3, b=.66, db=-19, near=.3, rate=.92)
P("138073", 387, hit=8.99, a=8.95, b=9.6, db=-14, near=.8, wide=.5); P("382634", 388, a=1.2, b=1.62, db=-18, near=.9, fin=.05, fout=.1)
# ---- Australia: his walk
F.bed("414411", 400, 446, 3.0, 8.0, db=-43)
for f, h in ((398, 2.945), (407, 6.355), (416.5, 1.845), (426, 5.22), (435.5, .725)): P("398778", f, hit=h, a=h - .04, b=h + .28, db=-19, near=.8, room=-99, pan=.1)
P("214232", 409, hit=3.55, a=3.5, b=4.0, db=-16, near=.5, rate=1.18, fout=.3, room=-99, pan=.3)
# ---- he pulls it out, it slaps the chief
lecet(456, -18); P("330247", 463, a=.62, b=1.06, db=-17, near=.8, pan=(-.1, .2), fin=.06); P("330247", 474, a=.75, b=1.0, db=-15, near=.8, rate=.86, pan=.2)
lecet(482, -16, .85, wide=.4); P("360942", 486, hit=.04, a=0, b=.4, db=-10, near=.7, pan=-.3)
# ---- the shove, he flies out
P("346694", 514, hit=.55, a=.5, b=.9, db=-10, pan=.2, rate=1.1, shelf=6); P("180005", 515, hit=.42, a=.3, b=.66, db=-19, near=.3, rate=.92, pan=.4)
P("195849", 529, hit=4.4, a=4.3, b=4.8, db=-15); P("346692", 536, hit=.5, a=.45, b=.95, db=-10, shelf=7); P("221650", 538, a=.74, b=1.35, db=-20, near=.8, fout=.25)
P("138073", 584, hit=2.33, a=2.29, b=2.75, db=-21, near=.8); P("382634", 586, a=2.3, b=2.85, db=-22, near=.9, fin=.05, fout=.2)
P("382634", 604, a=3.6, b=4.3, db=-20, near=.9, fin=.05, fout=.3, pan=-.4)                     # what is left of the tweezers
P("423959", 615, a=3.0, b=3.7, db=-19, near=.8)
# ---- the animals: each one has its voice
P("32912", 641, hit=4.855, a=4.8, b=5.05, db=-11, near=.7); P("146977", 641, hit=.165, a=.13, b=.5, db=-16); babi(643, 0, -15, pan=.5); tikus(657, 1, -15, pan=-.5)
tikus(666, 2, -14); P("333351", 670, a=0, b=.6, db=-15, near=.8, wide=.5)
P("271456", 683, a=3.68, b=3.82, db=-18, near=.9, pan=.3); P("346694", 688, hit=.55, a=.5, b=.9, db=-7, shelf=8); P("346692", 702, hit=.5, a=.45, b=.95, db=-17, pan=-.3)
babi(706, 1, -13); P("167454", 713, a=3.22, b=3.9, db=-14, near=.8)
tikus(728, 0, -17, pan=-.4); babi(734, 2, -17, pan=.4); P("146977", 745, hit=.165, a=.13, b=.6, db=-10, rate=.9)
tikus(762, 3, -16, pan=(-.3, -.1)); babi(785, 3, -14, pan=(-.4, 0))
# ---- the cage: straw, the door, he drinks, the torch
P("259697", 797, a=6.15, b=6.5, db=-19, near=.6, fin=.04, fout=.15, pan=.2); P("259697", 806, a=4.4, b=4.95, db=-16, near=.6, fin=.04, fout=.2, wide=.5)
teguk(868, 0, -7, shelf=4); teguk(879, 1, -9, shelf=4); P("249931", 884, hit=.72, a=.69, b=.9, db=-21, near=.9, pan=-.5); P("180005", 897, hit=.42, a=.3, b=.66, db=-17, near=.3)
P("181271", 911, hit=.5, a=.42, b=.75, db=-14, near=.9); P("181271", 918, hit=1.13, a=1.08, b=1.4, db=-16, near=.9); P("181271", 924, hit=2.48, a=2.42, b=2.75, db=-15, near=.9)
# ---- home: fridge, bed, breath
P("32912", 939, hit=1.945, a=1.9, b=2.1, db=-19, near=.7, pan=.2); P("426363", 949, hit=.17, a=.1, b=.6, db=-11, shelf=6, pan=.2); P("167454", 953, a=1.86, b=2.15, db=-16, near=.8)
P("195794", 964, a=8.1, b=8.9, db=-15, near=.3, shelf=3, pan=.4, fin=.1, fout=.2)
P("240139", 990, a=.25, b=1.35, db=-17, near=.3, pan=(-.4, .5), shelf=3, fin=.08, fout=.3); P("240139", 1030, a=1.62, b=2.2, db=-18, near=.3, pan=(.6, -.3), shelf=3, fin=.05, fout=.25)
P("145364", 1043, hit=.55, a=.46, b=.9, db=-18, near=.3, rate=1.12, pan=-.3)
P("339951", 1057, hit=1.36, a=1.33, b=1.5, db=-17, near=.8, pan=-.5); P("339951", 1059, hit=16.485, a=16.45, b=16.62, db=-17, near=.8, pan=.5)
P("330247", 1093, a=.75, b=1.08, db=-16, near=.8); P("330247", 1121, a=.62, b=1.15, db=-15, near=.8, rate=.85)
P("207779", 1125, a=.3, b=.95, db=-19, near=.3, pan=-.4); P("377046", 1128, hit=1.02, a=1.0, b=1.75, db=-13, near=.6, wide=.5)
P("233161", 1146, a=.44, b=1.45, db=-26, near=.2, pan=-.7, fout=.3)
P("157835", 1160, a=1.0, b=1.45, db=-14, near=.2, fout=.1); P("162894", 1164, a=.3, b=.95, db=-15, near=.7, wide=.4, fin=.05, fout=.2)
P("383335", 1184, a=0, b=.5, db=-14, near=.3); P("383334", 1190, hit=.2, a=.17, b=.72, db=-14, near=.7, pan=-.4)
# ---- the tenth day: lamp, page, the camera goes in
P("369924", 1203.5, hit=2.28, a=2.24, b=2.9, db=-13, lp=5000); P("365610", 1206, a=.4, b=.73, db=-17, near=.7, pan=(.3, .6))
P("330247", 1228, a=.62, b=1.0, db=-19, near=.8, pan=.3, fin=.06); P("157835", 1242, a=13.0, b=13.4, db=-18, near=.2)
P("79390", 1253, a=.9, b=1.6, db=-17, near=.8, shelf=3, wide=.6, room=-99, fin=.05, fout=.2)
P("180005", 1299, hit=.42, a=.3, b=.66, db=-14, near=.3, rate=.9, pan=-.4)
lecet(1318, -14, .78, wide=.5); P("423959", 1346, a=2.0, b=2.8, db=-20, near=.8, wide=.5)
P("335760", 1372, hit=.79, a=.76, b=1.1, db=-9, near=.7); P("207779", 1374, a=.45, b=1.0, db=-17, near=.3, rate=1.12, pan=.4)
P("346695", 1394, hit=.665, a=.62, b=1.05, db=-14, pan=.3)
teguk(1433, 1); teguk(1436, 0, -12); plung(1441.5, -16, rate=1.1); P("382634", 1450, a=3.6, b=4.4, db=-21, near=.9, fin=.08, fout=.3)
P("165600", 1461, a=0, b=.4, db=-17.5, near=.3)                                                          # the air goes out of his belly
# ---- the stage
F.bed("108510", 1477, 1553, 1.2, 6.8, db=-30, fade=.15); F.bed("108510", 1524, 1553, 3.0, 6.0, db=-28, fade=.12)
for f, h in ((1479, .105), (1488, .99), (1497, 2.375), (1506, 3.52)): P("405114", f, hit=h, a=max(0, h - .04), b=h + .25, db=-18, near=.8)
P("330965", 1498, hit=.355, a=.31, b=.6, db=-20, near=.6, pan=(-.2, .4)); P("119831", 1526, hit=.16, a=.14, b=.75, db=-18, near=.6)
F.save("out/film_sfx.wav")
if len(sys.argv) > 1:   # after mix.py: what is left on a phone speaker
    F.phone("out/voice_loud.wav", [("gulp hook", 184, 192), ("hip", 291, 298), ("sore", 325, 331), ("files", 355, 366), ("acid", 386, 398), ("post", 408, 416), ("splat", 485, 492), ("shove", 513, 520), ("body fall", 535, 542), ("tweezers", 584, 600), ("glass bang", 640, 647), ("mouse", 655, 662), ("splash mouse", 670, 680), ("kick", 687, 694), ("pig", 706, 714), ("pig slurp", 713, 724), ("head on table", 745, 752), ("gulp", 867, 874), ("carrot", 910, 920), ("fridge", 948, 956), ("snore", 964, 980), ("breath", 990, 1010), ("cough wife", 1042, 1050), ("belly", 1121, 1130), ("dishes", 1127, 1145), ("rooster", 1146, 1156), ("vomit", 1160, 1180), ("lamp", 1203, 1210), ("gasp", 1298, 1310), ("sore 2", 1317, 1325), ("slap glass", 1371, 1378), ("burp", 1461, 1472), ("applause", 1526, 1548), ("medal", 1525, 1535)])
