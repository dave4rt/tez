# python3 sfx_film.py -> out/film_sfx.wav. The film "tabung baja", 2289 frames at 30 per second. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action
import sys; sys.path.insert(0, "tools"); from foley import Foley
N = 2289; F = Foley(N); P = F.play; F.space("262659", "262660", wet=-17)
def takik(f, db=-12, pan=.3, rate=1.): P("334683", f, hit=.82, a=.78, b=1.3, db=db, near=.6, pan=pan, rate=rate)      # lever falls into its next notch
def balik(f, pan=.3, db=-10): P("214232", f, hit=1.52, a=1.46, b=2.3, db=db, near=.5, pan=pan)                         # lever slams: door locked
def gedebuk(f, db=-9, rate=1., pan=0., id2="346692", h2=.5): P("187136", f, hit=.38, a=.35, b=.65, db=db, near=.5, pan=pan, rate=rate); P(id2, f, hit=h2, a=h2 - .06, b=h2 + .4, db=db - 1, near=.6, pan=pan, shelf=6)
def erang(f, a, b, db=-9, rate=1., pan=0.): P("128227", f, a=a, b=b, db=db, near=.3, rate=rate, pan=pan)
def cebur(f, db=-12, pan=0., rate=1.): P("164591", f, hit=.93, a=.9, b=1.35, db=db, near=.7, pan=pan, rate=rate)
def kreot(f, db=-14, rate=1., pan=0.): P("398983", f, hit=.01, a=0., b=.24, db=db, near=.7, rate=rate, pan=pan)        # tin that gives way
def air(a, b, db=-38): F.bed("190915", a, b, 3.0, 8.0, db=db)                                                            # water round the steel, heard from inside
# ---- hook D (tested): door, four men drop
takik(5, -14, .25); takik(16, -13, .25, .93); balik(27, .2); P("48980", 33, hit=.12, a=.03, b=1.0, db=-8, near=.5, pan=-.35); P("234782", 32, a=.55, b=1.3, db=-16, near=.4, wide=.6, fin=.01, fout=.4)
# each man groans as he goes limp, then his own thud. Every thud = a bright knock (heard on a phone) on top of a recorded body fall
P("128227", 80, a=1.18, b=1.6, db=-3, near=.3, pan=-.4); P("399626", 86, a=.5, b=.95, db=-9, near=.3, pan=.4); P("128227", 90, a=2.17, b=2.55, db=-11, near=.3, pan=-.15, rate=.88); P("128227", 94, a=8.62, b=9.15, db=-9, near=.3, pan=.2, rate=.94)
for f, h, r, d, p, id2, h2 in ((87, .38, 1.12, -7, -.35, "346692", .5), (92, .38, .88, -7, .25, "346694", .48), (95, .7, .95, -6, -.15, "346693", .88), (98, .7, 1.15, -6, .35, "346695", .65)):
    P("187136", f, hit=h, a=h - .03, b=h + .27, db=d, near=.5, pan=p, rate=r); P(id2, f, hit=h2, a=h2 - .06, b=h2 + .4, db=d - 1, near=.6, pan=p, shelf=6)
for a, b in ((0, 711), (1902, 1952), (2073, 2145)): F.bed("219247", a, b, 1.0, 5.0, db=-48)
# ---- the money, the runway walk, the door, his hand
gedebuk(214, -13, 1.1); gedebuk(230, -11, .95); [P("365610", f, a=a, b=b, db=-19, near=.7, rate=r) for f, a, b, r in ((246, .4, .7, 1.), (253, 1.87, 2.1, 1.1), (260, 3., 3.2, .95))]; P("365610", 286, a=.45, b=.7, db=-15, near=.7, rate=.85)
JEJAK = (.105, .99, 2.375, 3.52)
def langkah(fr, db=-14, pan=0.): [P("405114", f, hit=JEJAK[i % 4], a=max(0, JEJAK[i % 4] - .04), b=JEJAK[i % 4] + .25, db=db, near=.8, shelf=4, pan=pan) for i, f in enumerate(fr)]
langkah((296, 305, 314, 323, 332))
P("48980", 345, hit=.12, a=.03, b=.9, db=-8, near=.5); balik(357); P("146977", 368, hit=.165, a=.13, b=.4, db=-14, near=.7, pan=.1)
# ---- he pulls at the lever, first night
[takik(f, -17, 0, r) for f, r in ((389, 1.), (398, .9))]; erang(400, 4.1, 4.4, -13); gedebuk(420, -8, 1.05); erang(422, 5.55, 5.9, -14, .95)
langkah((444, 452, 460), -17); gedebuk(484, -11, .9); P("429130", 489, a=3.0, b=3.6, db=-20, near=.6); [P("383742", f, hit=h, a=h - .12, b=h + .35, db=-9, near=.8, shelf=5, pan=p) for f, h, p in ((534, 3.45, -.3), (542, 6.02, .3))]
P("146977", 571, hit=.165, a=.13, b=.45, db=-13, near=.7, rate=.9)
# ---- morning: his head against the bunk; the hatch
gedebuk(607, -8, 1.1); erang(609, 5.55, 5.9, -11)
[P("146977", f, hit=.165, a=.13, b=.35, db=-18, near=.6, rate=r) for f, r in ((642, .85), (648, .9))]; P("426363", 662, hit=.17, a=.1, b=.8, db=-8, near=.5, shelf=4, rate=.85); P("318077", 698, a=.45, b=.85, db=-16, near=.5)
# ---- down the hatch, stuck twice, he drops
P("330247", 718, a=.75, b=1.0, db=-15, near=.8); P("330247", 725, a=.95, b=1.25, db=-15, near=.8, rate=.92); P("344415", 734, a=.1, b=.5, db=-13, near=.4); P("369924", 753, hit=2.28, a=2.24, b=2.9, db=-9, near=.5)
P("426363", 775, hit=.17, a=.1, b=.7, db=-8, near=.5, shelf=5); P("104003", 801, hit=.25, a=.22, b=.9, db=-10, near=.4); cebur(836, -5)
air(836, 1113); P("429130", 872, a=.55, b=1.2, db=-19, near=.5, rate=.8, pan=.4); P("318077", 878, a=.45, b=.85, db=-17, near=.5)
# ---- black: he slaps his own face, the ball lands, the lamp, the helmet, the floor
P("146977", 972, hit=.165, a=.13, b=.4, db=-9, near=.8, rate=1.15, shelf=5); P("369924", 1001, hit=3.87, a=3.83, b=4.6, db=-13, near=.4); P("249931", 1018, hit=.72, a=.69, b=.9, db=-13, near=.9, shelf=4)
P("426363", 1025, hit=.17, a=.13, b=.45, db=-10, near=.7, rate=1.1, shelf=5); P("48980", 1041, hit=.12, a=.03, b=.9, db=-11, near=.5, rate=.92); P("138073", 1087, a=2.0, b=2.8, db=-21, near=.6, wide=.6, fin=.1, fout=.3)
# ---- up on deck: they play cards, laugh; sea and horn; the pipe
P("365610", 1118, a=.45, b=.62, db=-19, near=.7, pan=-.3); cebur(1168, -13, .2); P("420716", 1176, a=.1, b=1.1, db=-13, near=.2, fin=.05, fout=.35, wide=.6, shelf=7)
cebur(1227, -5); P("423959", 1240, a=1.0, b=2.0, db=-17, near=.6, wide=.5, fin=.05, fout=.2)
# ---- helmet, spanner, bolt, oil lands on him
air(1227, 1438); P("426363", 1273, hit=.17, a=.13, b=.4, db=-17, near=.6); P("146977", 1281, hit=.165, a=.13, b=.5, db=-9, near=.7, rate=1.15, shelf=5); cebur(1322, -13)
[P("181634", f, a=a, b=b, db=-12, near=.7, pan=.3) for f, a, b in ((1346, .15, .5), (1355, 1.25, 1.6), (1362, 2.3, 2.6))]; P("79390", 1367, a=.3, b=.75, db=-18, near=.8, shelf=2)
P("249931", 1390, hit=.72, a=.69, b=.9, db=-15, near=.9, shelf=4); P("249931", 1411, hit=1.06, a=1.03, b=1.25, db=-14, near=.9, shelf=4); P("164593", 1436, hit=.14, a=.1, b=.75, db=-12, near=.7); takik(1449, -15); takik(1459, -17, .3); P("214232", 1439, hit=1.52, a=1.46, b=1.9, db=-14, near=.5)
# ---- gas in the blood, the tin on the string
air(1438, 1856); P("423959", 1486, a=3., b=3.5, db=-19, near=.7, fin=.05, fout=.15); P("164593", 1512, hit=.14, a=.1, b=.5, db=-14, near=.7, rate=1.1); kreot(1520, -15); kreot(1528, -14, .88); kreot(1532, -17, 1.05)
P("423959", 1566, a=5., b=5.9, db=-20, near=.7, fin=.1, fout=.3)
P("109355", 1630, hit=.06, a=.0, b=.75, db=-15, near=.6, fout=.35); P("382634", 1655, a=1.2, b=2.15, db=-14, near=.8, fin=.03, fout=.04, shelf=3); P("146977", 1684, hit=.165, a=.13, b=.35, db=-9, near=.8, rate=1.2, shelf=6)
P("369924", 1735, hit=6.15, a=6.1, b=6.8, db=-10, near=.5)
[P("193058", f, a=.05, b=.28, db=-16, near=.7, pan=-.4, rate=r) for f, r in ((1750, .9), (1758, .85))]; P("234782", 1754, a=.3, b=1.3, db=-19, near=.4, pan=-.4, fin=.1, fout=.3); P("367125", 1792, a=.3, b=1.2, db=-23, near=.3, pan=-.3, fin=.1, fout=.4)
# ---- the ball docks, bolts, cork out of the bottle
cebur(1838, -14); P("369924", 1857, hit=2.28, a=2.24, b=3.1, db=-7, near=.4)
P("209533", 1905, hit=.27, a=.15, b=.6, db=-13, near=.5); P("330247", 1916, a=.85, b=1.25, db=-14, near=.8, rate=.85); erang(1920, 7.0, 7.35, -13, .92); P("165600", 1930, a=0, b=.3, db=-14, near=.4); gedebuk(1941, -9, .95)
# ---- the wall lifts, gas pours in, the tyre is kicked
P("48980", 1953, hit=.12, a=.03, b=.8, db=-13, near=.5, wide=.5); P("367125", 1961, a=0, b=1.9, db=-17, near=.3, wide=.7, fin=.05, fout=.3)
P("429130", 2035, a=3.0, b=3.7, db=-17, near=.5, rate=.85); P("104003", 2055, hit=.25, a=.22, b=.8, db=-11, near=.5, pan=.3)
# ---- two tins; the door; paper; faces
kreot(2085, -19, 1.1); P("426363", 2094, hit=.17, a=.14, b=.35, db=-19, near=.7, rate=1.2); kreot(2106, -15); kreot(2112, -11, .9); kreot(2116, -11, 1.05); P("318077", 2131, a=.45, b=.85, db=-16, near=.5)
langkah((2145, 2154), -15, .4); P("90801", 2163, a=.95, b=1.25, db=-11, near=.6); takik(2175, -14); [P("146977", f, hit=.165, a=.13, b=.32, db=-19, near=.6, rate=r, pan=-.2) for f, r in ((2189, 1.05), (2196, .95))]
takik(2207, -11); P("48980", 2209, hit=.12, a=.03, b=.7, db=-10, near=.5, pan=.2); P("367125", 2210, a=.2, b=1.5, db=-19, near=.3, pan=.25, fin=.05, fout=.4)
P("109355", 2213, hit=.06, a=0, b=1.15, db=-10, near=.6, fout=.3); erang(2216, 4.1, 4.4, -13); erang(2224, 5.55, 5.9, -14, 1.08); [P("426363", f, hit=.17, a=.13, b=.35, db=-15, near=.6, rate=r, pan=-.2) for f, r in ((2227, .95), (2233, .85))]
P("382634", 2248, a=3.6, b=4.75, db=-15, near=.8, fin=.1, fout=.4, wide=.7)
F.save("out/film_sfx.wav")
if __name__ == "__main__" and len(sys.argv) > 1: F.phone("out/voice_mix.wav" if len(sys.argv) < 3 else sys.argv[2])
