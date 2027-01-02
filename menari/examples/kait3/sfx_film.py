# python3 sfx_film.py -> out/film_sfx.wav. Kucing mandi, 712 frames at 30 per second. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action
import sys; sys.path.insert(0, "tools"); from foley import Foley
F = Foley(711); F.space("262659", "262660", wet=-15); P = F.play
def siram(k, f, hit, a, b, db=-11, **o): P(k, f, hit=hit, a=a, b=b, db=db, wide=.35, near=.8, fout=.5, **o)
def meong(f, n, db=-19, **o): a, b = [(1.45, 2.3), (5.5, 6.4), (8.4, 9.35), (10.65, 11.6), (14.05, 14.95)][n]; P("214759", f, a=a, b=b, db=db, near=.3, **o)
F.bed("138073", 0, 307, 9.6, 13.9, db=-44); F.bed("138073", 577, 711, 3.4, 9.0, db=-44)
F.bed("145298", 4, 60, 4.0, 9.0, db=-31); F.bed("145298", 60, 72, 13.0, 17.0, db=-43); F.bed("145298", 72, 99, 14.0, 17.0, db=-40); F.bed("145298", 99, 148, 5.0, 9.0, db=-42)
# hook: the door, he dances with wet feet, one foot slips back when he sees the cat
P("216878", 2, a=.97, b=1.35, db=-17, near=.5, pan=.3, fout=.1); P("195849", 11, hit=4.42, a=4.35, b=5.0, db=-12, pan=.6)
meong(13, 0, -17, pan=0)
for i, f in enumerate([22, 30, 39, 47, 56]): a = [2.03, 4.15, 7.78, .03][i % 4]; P("382649", f, hit=a + .05, a=a, b=a + .28, db=-23 - (i == 4) * 3, near=.8, pan=(-.35 if i % 2 else .35), wide=.3)
P("189678", 75, a=.2, b=.7, db=-17, near=.8, pan=.1); P("138073", 76, a=6.6, b=7.6, db=-20, near=1, pan=.2, wide=.2); meong(118, 3, -19)
# shampoo and scrubbing: soapy hands, close to the ear
P("178021", 152, a=1.9, b=2.7, db=-8, pan=.25, near=1); P("178021", 174, a=5.4, b=6.25, db=-9, pan=(-.4, .4), near=1, wide=.3)
# the shower runs in every bathroom clip; louder where the lens is close to it
F.bed("145298", 148, 196, 4.0, 9.0, db=-36); F.bed("145298", 196, 224, 4.0, 9.0, db=-29); F.bed("145298", 224, 250, 13.0, 17.0, db=-37); F.bed("145298", 283, 307, 13.0, 17.0, db=-37); F.bed("145298", 599, 630, 13.0, 17.0, db=-37); F.bed("145298", 630, 672, 4.0, 9.0, db=-30); F.bed("145298", 672, 696, 4.0, 9.0, db=-35)
siram("416496", 199, .30, .10, 1.3, -17)
# he dances again: bare wet feet
for i, f in enumerate([182, 190, 676, 684, 693]): a = [2.03, 4.15, 7.78, .03, 2.03][i]; P("382649", f, hit=a + .05, a=a, b=a + .28, db=-21, near=.8, pan=(-.35 if i % 2 else .35), wide=.3)
# the sea in its head
P("389620", 252, a=.2, b=1.5, db=-17, wide=.5, fin=.15, fout=.3) if True else None
P("137028", 274, hit=.42, a=.05, b=.85, db=-14, pan=(.3, 0), near=.9)            # swallowed
P("146962", 285, a=.1, b=.8, db=-14, near=.2, pan=-.2)                           # the cat draws back: a short hiss
# hallway: steps, door
B = [(2.03, 2.31), (4.15, 4.43), (7.78, 8.06), (.03, .31)]   # bare feet
for i, f in enumerate([305, 313, 321, 329, 337, 345]): a, b = B[i % 4]; P("382649", f, hit=a + .05, a=a, b=b, db=-20 - 1.0 * max(0, i - 2), pan=(.5 - .2 * i if i < 3 else 0), near=.8)
P("138084", 365, hit=2.02, a=1.9, b=2.7, db=-11, wide=.2); P("104102", 372, hit=.12, a=.07, b=.6, db=-19, near=.4)
for i, f in enumerate([378, 386, 394]): a, b = B[(i + 1) % 4]; P("382649", f, hit=a + .05, a=a, b=b, db=-19, near=.8); P("189678", f, hit=1.08, a=1.0, b=1.3, db=-22, near=.9)   # wet feet
P("138073", 398, a=1.4, b=2.55, db=-17, near=1, pan=(-.3, .3), wide=.3)
meong(434, 2, -20); meong(464, 3, -12)
P("431535", 484, a=.9, b=1.75, db=-14, near=.9, pan=(-.3, 0)); 
meong(512, 1, -25, lp=1100)                                                     # it calls behind the door
P("382649", 517, hit=4.15, a=4.10, b=4.35, db=-20, near=.9, pan=-.3); P("221650", 520, a=1.35, b=1.62, db=-19, near=.9, pan=-.2); P("189678", 524, a=.2, b=.6, db=-19, near=.8)          # paws on his wet heel, it slips
# the joke: five tugs, wet back on the floor
for i in range(5): P("221650", 529 + i * 10, a=[1.35, 3.5, 5.7, 7.95, 1.5][i], b=[1.62, 3.77, 5.97, 8.22, 1.77][i], db=-15, near=.9, pan=(.3, -.1), rate=[1, .95, 1.05, .9, 1][i], fin=.03); 
P("235535", 549, a=.28, b=.62, db=-19, near=.6); P("235535", 569, a=.5, b=.95, db=-19, near=.6, rate=.92)
# foam in his eyes, the water, his hand in front of it
meong(580, 4, -20, pan=-.2)
P("178021", 602, a=9.0, b=9.9, db=-19, pan=(.3, -.3), near=1)
siram("418417", 634, .10, .08, 1.3, -18)
F.save("out/film_sfx.wav")
