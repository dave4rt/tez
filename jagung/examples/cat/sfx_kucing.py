# Wet cat: every effect is a real CC0 recording (sfx/SUMBER.txt), on the frame of its movement. Nothing for camera, light, text or faces.
import sys; sys.path.insert(0, "tools")
from foley import Foley
F = Foley(681); P = F.play; F.space("262660", "262659", wet=-19)   # hand claps in a bathroom = its echo
def drops(*rows):   # single drops that fall in a real bathroom, after a bucket was emptied
    D = [("415669", 3.8), ("415670", 4.48), ("415669", 4.43), ("416496", 3.535), ("415669", 6.34), ("415670", 5.35), ("416496", 5.31), ("415669", 5.75)]
    for i, (f, db) in enumerate(rows): k, h = D[i % len(D)]; P(k, f, hit=h, a=h - .012, b=h + .3, db=db, fin=.003, fout=.22, hp=150, pan=(-.7, .6, -.3, .8, .15, -.85)[i % 6], near=1, wide=.1)
# --- the room: an extractor fan, far below everything, so that nothing sounds cut out
F.bed("219247", 0, 612, 2, 14, db=-53, fade=.25); F.bed("219247", 663, 682, 2, 14, db=-53, fade=.25)
# --- hook
P("418417", 5, hit=.25, a=.085, b=.95, db=-14, fin=.02, fout=.55, pan=-.35, wide=.6)                     # a bucket emptied in a bathroom
P("191938", 21, hit=.95, a=.74, b=1.75, db=-8, fin=.02, fout=.35, hp=250, pan=(-.35, .1), near=.3)           # a cat screams
P("346694", 27, hit=.46, a=.4, b=.85, db=-22, lp=2500); P("208689", 28, hit=6.42, a=6.36, b=6.62, db=-29, fin=.03, fout=.1, hp=200)   # it lands on wool
P("199453", 38, hit=.3, a=.27, b=.95, db=-15, hp=60, fout=.2, pan=-.55); P("91040", 51, hit=.36, a=.33, b=.62, db=-26, rate=1.2, hp=90, fout=.12, pan=-.7); P("91040", 60, hit=.055, a=.03, b=.3, db=-33, rate=1.25, hp=90, fout=.12, pan=-.7)   # a plastic water bucket is hit, a plastic bin bounces
P("333350", 41, a=1.86, b=3.3, db=-24, fin=.03, fout=.3, hp=200, pan=(.75, .3), wide=.3)   # what is left of the water runs down his jumper, close to the right ear
drops((79, -29),)
P("189678", 86, hit=1.04, a=1.0, b=1.27, db=-10, shelf=6, fin=.01, fout=.08, hp=250, pan=-.1)   # a foot slips in a bathtub
P("382649", 114, hit=6.35, a=6.32, b=7.0, db=-9, fin=.03, fout=.4, wide=.6); P("406665", 114, hit=.52, a=.5, b=1.8, db=-12, fin=.003, fout=.6, rate=.8)   # splash in a bathtub + something heavy dunked into one
P("320330", 116, hit=2.5, a=2.4, b=3.65, db=-20, fin=.05, fout=.8, wide=.8)                 # the rush of the wave that covers the lens
# --- in the tub: waves in a bathtub, a plop when it climbs on him, he goes under
P("389620", 139, a=.15, b=1.75, db=-23, fin=.15, fout=.45, pan=(-.6, .5), wide=.5); P("389621", 212, hit=1.32, a=.25, b=2.0, db=-20, fin=.2, fout=.3, pan=(.4, -.2), wide=.5)
P("322391", 230, hit=.5, a=.25, b=1.2, db=-20, fin=.04, fout=.4)
P("423959", 234, a=.2, b=1.25, db=-23, fin=.06, fout=.15, lp=2600, wide=.6)                 # bubbles through a straw, heard from under water
# --- hair dryer: click, runs up, runs; click, runs down while the lens dives into the fur
P("213910", 266, hit=.17, a=.13, b=1.85, db=-23, shelf=5, fin=.004, fout=.22, hp=110, pan=(-.8, -.3), wide=.4); P("213910", 334, hit=6.72, a=5.72, b=7.2, db=-23, shelf=5, fin=.22, fout=.45, hp=110, pan=(-.3, -.75), wide=.4)
for f, g in ((285, -31), (302, -30), (316, -29), (328, -27)): P("330964", f, hit=.62, a=.5, b=.95, db=g, fin=.05, fout=.25, lp=3500)
P("254080", 322, a=2.75, b=4.85, db=-11, fin=.3, fout=.25, hp=50, shelf=5, wide=.4, near=.2, room=-99)   # warm and dry it purrs; the lens is inside the fur, so it is all around
# --- in the fur: nothing but the dryer that runs down. Then a second bucket
P("417786", 391, hit=.22, a=.08, b=1.15, db=-14, fin=.02, fout=.4, pan=.2, wide=.6)
P("406665", 417, hit=.52, a=.5, b=1.7, db=-13, fin=.003, fout=.6, lp=6000, room=-99)          # a head dunked into a bathtub
P("138073", 424, a=3.95, b=5.6, db=-15, fin=.08, fout=.4, hp=250, pan=(-.7, -.2), wide=.4)   # a wet mop drips into a bucket = a wet cat over a tub
drops((468, -29),)
# --- cold: shakes itself, sneezes
P("330967", 503, hit=.44, a=.36, b=1.3, db=-16, shelf=4, fin=.03, fout=.3, hp=120, pan=(.6, -.6), wide=.4); P("330965", 506, hit=.33, a=.25, b=1.2, db=-18, shelf=4, fin=.02, fout=.3, hp=150, pan=(-.7, .7), wide=.4); P("333351", 509, hit=.06, a=.03, b=.6, db=-23, fout=.25, pan=.2); drops((513, -27), (521, -28), (530, -31))   # a wet cloth and gloves flapped, water flies
P("418158", 539, hit=2.53, a=2.46, b=2.9, db=-17, fin=.01, fout=.12, hp=120)       # a real cat sneezes
drops((549, -30),)
P("162804", 566, a=.05, b=.44, db=-27, hp=300, pan=-.85, wide=.1); P("366083", 576, a=3.3, b=4.2, db=-23, fin=.05, fout=.2, hp=300, pan=(-.6, .85), wide=.1)   # clockwork is wound up, a wind-up toy runs over tiles
# --- the walls fall, jungle, tiger
P("351422", 600, hit=.235, a=.18, b=.55, db=-17, hp=60); P("146977", 614, hit=.14, a=.12, b=.65, db=-9, rate=.75, fout=.25); P("104003", 614, hit=.26, a=.2, b=1.1, db=-14, fout=.6); P("349271", 618, hit=.62, a=.55, b=1.1, db=-23, fout=.3, pan=.3)   # wood cracks, a desk crashes down, a plank in an empty hall
P("414411", 606, a=3, b=5.1, db=-36, fin=.35, fout=.4, hp=180, room=-99, wide=.9)                     # insects and birds in a Brazilian forest
P("223978", 624, a=7.45, b=8.25, db=-11, fin=.1, fout=.2, hp=110, shelf=7, room=-99, pan=-.45, near=.4); P("346695", 642, hit=.63, a=.58, b=.95, db=-27, lp=1500)   # a lion growls
P("223978", 658, hit=4.8, a=4.12, b=5.45, db=-8, fin=.1, fout=.3, hp=110, shelf=6, room=-99, pan=(-.4, 0), near=.3, wide=.5); P("346692", 659, hit=.48, a=.44, b=.95, db=-17, lp=2500)   # and roars
# --- the cat's own voice in every scene: one small cat that meows (214759) and cries when it is excited (370160)
CRY = [(.92, 1.6), (2.8, 3.72), (4.92, 6.05)]; MEW = [(1.48, 2.26), (5.66, 6.42), (8.46, 9.2), (10.76, 11.56), (14.14, 14.82)]
def cry(i, f, db, pan=0., **k): P("370160", f, pan=pan, near=.3, wide=.1, a=CRY[i][0], b=CRY[i][1], db=db, fin=.02, fout=.12, hp=300, **k)
def mew(i, f, db, pan=.12, **k): P("214759", f, pan=pan, near=.5, wide=.1, a=MEW[i][0], b=MEW[i][1], db=db, fin=.03, fout=.12, hp=350, **k)
mew(3, 62, -15, pan=.3); cry(1, 88, -12)                                                    # on his face; falling
mew(4, 146, -13, pan=-.3); mew(1, 184, -15, pan=-.35); cry(2, 206, -12); mew(2, 246, -15)              # swimming, climbing, on top of him
mew(0, 282, -14); cry(2, 391, -11, rate=1.06)                                       # in the wind of the dryer; the second bucket
mew(4, 445, -14); mew(3, 480, -14, tremble=(9, .5)); mew(1, 519, -14, rate=1.04, tremble=(10, .5)); mew(2, 554, -11, tremble=(9, .45)); mew(0, 576, -13, rate=.96, tremble=(8, .4))   # cold: the voice shivers
P("146972", 602, a=.27, b=.85, db=-15, fin=.02, fout=.15, hp=250)                                                         # the wall cracks behind it
# --- teeth that chatter: real taps of a finger nail on hollow wood, close together
TAP = [.17, .33, .45, .54, .93, 1.03, 1.14, 1.28, 1.5]
import random; R = random.Random(4)
def teeth(f0, f1, db):
    f, n = f0, 0
    while f < f1: h = TAP[(n * 4 + n // 9) % 9]; P("431535", f, hit=h, a=h - .008, b=h + .045, db=db + R.uniform(-4, 1), fin=.002, fout=.03, hp=500, rate=(1.1, 1.22)[n % 2], room=-30, pan=(.3, -.1)[n % 2], near=1, wide=0); f += (1.8, 2.7)[n % 2] + R.uniform(-.25, .25); n += 1
teeth(466, 480, -15); teeth(498, 503, -15); teeth(523, 531, -15); teeth(544, 553, -15); teeth(566, 575, -15)
F.save("out/sfx.wav")
