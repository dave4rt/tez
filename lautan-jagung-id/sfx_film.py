# python3 sfx_film.py : real CC0 recordings on the frames of the whole film (sources: sfx/SUMBER.txt) -> out/sfx.wav
import sys, math; sys.path.insert(0, "tools"); from foley import Foley
from peta import inv
F = Foley(2062)
# every line below is written on the frames of the English film; I() puts it on the frame of the Indonesian one
_play = F.play; F.play = lambda k, f, *a, **o: _play(k, inv(f) if f >= 0 else f, *a, **o); asli = _play
def klik(f, p=0, db=-11): F.play("164219", f, hit=.15, a=.13, b=.5, db=db, pan=p, shelf=4); F.play("345485", f, hit=.05, a=.03, b=.13, db=db - 5, pan=p)
def pecah(f, db=-10): F.play("351422", f, hit=1.71, a=1.66, b=2.3, db=db, rate=.85, wide=.6); F.play("164747", f + 1, a=15.1, b=16.3, db=db - 5, fout=.4, wide=.6)
def butir(f, f2, db=-21, lp=0):
    f, f2 = inv(f), inv(f2)
    while f2 - f > 105: asli("245674", f, a=.8, b=4.4, db=db, fin=.15, fout=.35, wide=.8, shelf=3, lp=lp); f += 96
    asli("245674", f, a=.8, b=.8 + (f2 - f) / 30, db=db, fin=.15, fout=.35, wide=.8, shelf=3, lp=lp)
def hum(f, f2, db, lp=0, k="340627"):   # one long machine sound in pieces that overlap
    L = 132; f, f2 = inv(f), inv(f2)
    while f < f2: e = min(f2, f + L); asli(k, f, a=1, b=1 + (e - f + 10) / 30, db=db, fin=.3, fout=.33, wide=.7, lp=lp); f += L
KR = [("166510", .04, .3), ("223154", .06, .4)]
def kerikil(fr, db=-22, p=0):           # shoes on the gravel, never the same step twice
    for i, f in enumerate(fr): k, h, b = KR[i % 2]; F.play(k, f, hit=h, a=0, b=b, db=db, pan=p, rate=[1, .93, 1.08, .97][i % 4])
def langkah(at, path, beat, step):
    n = max(1, round(sum(math.dist(a, b) for a, b in zip(path, path[1:])) / step)); return [at + (i + 1) * beat for i in range(n)]
AN = [3.54, 7.37, 15.49]
def anak(fr, db=-21, p=0, lp=0):        # boots on steel rungs
    for i, f in enumerate(fr): F.play("219303", f, hit=AN[i % 3], a=AN[i % 3] - .04, b=AN[i % 3] + .22, db=db, pan=p, rate=[1, 1.08, .94, 1.12][i % 4], lp=lp)
def kerak(f, db=-15, i=0): t = [5.76, 6.15, 11.12, 10.09][i % 4]; F.play("164747", f, hit=t, a=t - .03, b=t + .3, db=db, wide=.4); F.play("346692", f, hit=.5, a=.46, b=.75, db=db + 1)
# hook (as tested)
klik(5, -.4); F.play("119436", 7, a=.05, b=1.1, db=-23, fin=.05, fout=.3, wide=.5); F.play("119436", 28, a=1, b=5.6, db=-30, fout=.3, lp=700)
F.play("346694", 30, hit=.52, a=.46, b=.9, db=-15, shelf=5); pecah(40); butir(46, 150); F.play("59317", 56, hit=1.75, a=1.7, b=2.2, db=-17, pan=-.4); F.play("59317", 83, hit=4.5, a=4.45, b=4.9, db=-16, pan=-.4)
F.play("104035", 86, a=.1, b=1.1, db=-15, fout=.35, wide=.6); F.play("245681", 159, a=.2, b=.7, db=-23, fout=.2)
# morning: bicycle, lid, padlock, money, climb
F.play("17923", 176, a=1, b=2.3, db=-22, fin=.06, fout=.3, pan=(.3, -.5)); kerikil(range(184, 209, 6), -22, -.2)
F.play("164220", 215, hit=.24, a=.2, b=.75, db=-13, pan=-.2); F.play("164649", 222, hit=.12, a=.08, b=.4, db=-21, pan=-.1, shelf=4); F.play("10420", 234, a=.05, b=.6, db=-23, fout=.1, pan=-.4)
anak(range(255, 280, 4), -21); kerikil([258, 263, 268], -25, -.4); anak([306, 314, 322], -22); kerak(331, -14, 0)
# crust
kerak(348, -14, 1); kerak(403, -16, 3); kerak(366, -11, 2); F.play("164747", 384, a=13, b=13.35, db=-20); pecah(390, -13); kerikil(range(420, 446, 9), -24)
for i, f in enumerate(range(449, 500, 9)): kerak(f, -21, i)
anak([481, 487, 493, 505, 511], -25, -.5); F.play("389170", 506, hit=.18, a=.1, b=.45, db=-19, pan=.2)
# outside: finger in the lid, tug of war, fall
kerikil([529, 536], -23); klik(540, -.3, -12)
# the iron bar: behind the lock, it bends with a long creak, he is set down, it springs out and falls
F.play("164649", 562, hit=.12, a=.08, b=.55, db=-22, shelf=4, pan=-.3); F.play("59317", 563, hit=4.5, a=4.45, b=4.9, db=-22, pan=-.2)
F.play("172407", 584, a=1.4, b=2.35, db=-20, fin=.12, fout=.12, rate=.85, shelf=3); F.play("164649", 594, hit=.26, a=.2, b=.55, db=-20, rate=1.1, pan=-.2)
F.play("59317", 603, hit=8.77, a=8.72, b=9.4, db=-13, pan=-.1); F.play("59317", 614, hit=10.81, a=10.76, b=11.5, db=-12, pan=.3, rate=.92); F.play("346695", 602, hit=.67, a=.6, b=1.1, db=-13); F.play("166510", 602, hit=.04, a=0, b=.35, db=-11, rate=.88)
for i, (f, d) in enumerate([(651, -21), (660, -18), (672, -14)]): F.play("346692", f, hit=.5, a=.46, b=.8, db=d, rate=[1, .95, .88][i], pan=.2)
F.play("245674", 683, a=1.6, b=2.6, db=-15, fin=.02, fout=.35, pan=.1, wide=.4); F.play("166510", 683, hit=.04, a=0, b=.35, db=-17, rate=.9)
kerikil([709], -17, .4); kerikil([718, 724], -23); F.play("164649", 728, hit=.12, a=.08, b=.4, db=-17, shelf=4, pan=-.2); F.play("164220", 740, hit=.24, a=.2, b=.75, db=-16, rate=.93, pan=-.3)
# the cap inside
kerak(772, -16, 1); kerak(789, -15, 2); butir(771, 806, -25)
kerikil([815, 824], -23); F.play("164649", 839, hit=.26, a=.2, b=.5, db=-21, pan=.4); F.play("164649", 863, hit=.12, a=.08, b=.55, db=-17, shelf=4, pan=.4); kerikil([872, 876, 880], -22, .2); anak([886, 890, 894], -22, .4)
# the truck
kerikil([896, 905], -22, -.1); F.play("333917", 917, a=14.3, b=16.7, db=-17, fin=.7, fout=.4, pan=(-.8, -.2)); F.play("346692", 956, hit=.5, a=.46, b=.8, db=-11, shelf=4, pan=-.1)
F.play("137743", 960, a=3.0, b=3.35, db=-17, pan=0, wide=.3); F.play("137743", 970, a=3.3, b=3.7, db=-16, wide=.3); F.play("164764", 980, a=8.9, b=9.4, db=-18, fout=.15); F.play("267903", 993, hit=10.86, a=10.3, b=11.6, db=-15, pan=-.3, fout=.3)
F.play("125169", 997, a=.3, b=5.4, db=-28, fin=.2, fout=.8, wide=.6, pan=-.4); F.play("389170", 1018, hit=.18, a=.05, b=.5, db=-18, rate=.85, pan=-.4); F.play("164220", 1024, hit=.24, a=.2, b=.75, db=-12, rate=.85, pan=-.4)
kerikil([1047, 1056], -23); F.play("164649", 1066, hit=.12, a=.08, b=.55, db=-18, shelf=4, pan=-.1)
for i, f in enumerate([1116, 1125, 1134]): F.play("346692", f, hit=.5, a=.46, b=.75, db=-24, lp=900, rate=[1, .93, 1.07][i])
# the press
klik(1158, -.1, -9); F.play("119436", 1161, a=.05, b=2.0, db=-20, fin=.05, fout=.5, wide=.5); F.play("59317", 1186, hit=4.51, a=4.46, b=5.0, db=-15); hum(1180, 1230, -26)
F.play("164747", 1205, a=9.9, b=11.0, db=-19, fout=.3, wide=.5)
# inside: everything runs down
hum(1228, 1505, -33, 600); butir(1242, 1300, -24); kerak(1254, -14, 3); kerak(1276, -16, 1); pecah(1305, -15); F.play("104038", 1309, a=.25, b=1.2, db=-18, fout=.3); butir(1306, 1420, -19); [F.play("164747", f, a=a, b=a + .4, db=-21, fout=.2) for f, a in ((1356, 10.0), (1371, 15.2))]; F.play("164764", 1384, a=8.9, b=9.7, db=-19)
for i, f in enumerate([1389, 1396, 1403, 1410]): F.play("137743", f, a=[3.0, 3.25, 3.45, 3.1][i], b=[3.25, 3.5, 3.7, 3.35][i], db=-18, wide=.4)
butir(1424, 1482, -23); F.play("137743", 1430, a=3.0, b=3.3, db=-20); F.play("137743", 1441, a=3.4, b=3.7, db=-19); F.play("104033", 1458, a=.35, b=1.35, db=-12, fout=.35, wide=.4); F.play("164747", 1482, a=4.6, b=4.85, db=-20); F.play("59317", 1497, hit=8.77, a=8.72, b=9.25, db=-10, pan=.4); F.play("164747", 1498, a=16.3, b=17, db=-18, pan=.4)
# outside again: the noise, the truck is full
hum(1507, 1710, -22); F.play("125169", 1507, a=.3, b=3.8, db=-25, fin=.1, fout=.4, pan=-.3); F.play("59317", 1539, hit=10.81, a=10.76, b=11.2, db=-16, pan=.5); F.play("346695", 1575, hit=.67, a=.6, b=1.1, db=-14, pan=.1)
[F.play("346692", f, hit=.5, a=.46, b=.8, db=-13, rate=q, pan=-.1, shelf=4) for f, q in ((1592, 1),)]; F.play("245674", 1577, a=1.6, b=2.9, db=-18, fin=.03, fout=.4, wide=.5); F.play("59317", 1660, hit=10.81, a=10.76, b=11.2, db=-13, pan=.4); F.play("333917", 1605, a=15.3, b=17.3, db=-18, fin=.3, fout=.7, pan=(.0, -.8))
kerikil([1685, 1690, 1695, 1700, 1705], -17, -.2); klik(1710, 0, -8); F.play("164220", 1710, hit=.24, a=.2, b=.75, db=-14)
anak(range(1732, 1784, 5), -19); anak([1789, 1794, 1799], -23, -.3)
# inside: silence, only the two of them
F.play("166510", 1808, hit=.04, a=0, b=.35, db=-13, rate=.9, pan=-.3); asli("137743", 1825, a=3.05, b=3.45, db=-19); asli("137743", 1855, a=3.45, b=3.8, db=-18); asli("164747", 1866, hit=5.76, a=5.73, b=6.06, db=-12, wide=.4); asli("346692", 1866, hit=.5, a=.46, b=.75, db=-14); asli("104035", 1828, a=.15, b=.75, db=-19, fout=.25, rate=.95); F.play("389170", 1890, hit=.18, a=.1, b=.4, db=-19); F.play("389170", 1900, hit=.18, a=.1, b=.45, db=-22, rate=.85)
asli("137743", 1890, a=3.1, b=3.6, db=-16); asli("137743", 1907, a=3.4, b=3.75, db=-17); asli("104035", 1893, a=.2, b=.75, db=-20, fout=.25, rate=.92); kerakA = asli("164747", 1911, hit=11.12, a=11.09, b=11.5, db=-17, wide=.4)
F.play("166510", 1941, hit=.04, a=0, b=.2, db=-26, pan=-.5); butir(1905, 1935, -34)
F.play("245681", 1992, a=.1, b=1.0, db=-19, fin=.25, fout=.25, wide=.8); 
F.save("out/sfx.wav")
