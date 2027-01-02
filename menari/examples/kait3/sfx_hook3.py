# python3 sfx_hook3.py S|T|P -> out/hook_<v>_sfx.wav : shower, bathtub, door. Real CC0 recordings only (sfx/SUMBER.txt). Frames at 30 per second, 148 frames
import sys; sys.path.insert(0, "tools"); from foley import Foley
v = sys.argv[1]; F = Foley(148); P = F.play; F.space("262659", "262660", wet=-15)
def meong(f, n, db=-18, **o): a, b = [(1.45, 2.3), (5.5, 6.4), (8.4, 9.35), (10.65, 11.6), (14.05, 14.95)][n]; P("214759", f, a=a, b=b, db=db, near=.3, **o)
if v == "S":
    F.bed("145298", 0, 60, 4.0, 9.0, db=-35); F.bed("145298", 60, 99, 13.0, 17.0, db=-36); F.bed("145298", 99, 148, 5.0, 9.0, db=-33)
    for i, f in enumerate([4, 13, 21, 30, 38, 47]): a = [2.03, 4.15, 7.78, .03][i % 4]; P("382649", f, hit=a + .05, a=a, b=a + .28, db=-17 + (i > 2) * 2, near=.8, pan=(-.4 if i % 2 else .4), wide=.3)      # wet feet on the beat
    meong(16, 0, -15, pan=-.2); meong(118, 3, -19)
if v == "T":
    F.bed("138073", 0, 148, 9.6, 13.9, db=-44); P("382649", 6, hit=6.42, a=6.15, b=7.2, db=-14, wide=.4, near=.8, fout=.4); P("406665", 6, hit=.55, a=.45, b=1.1, db=-14, wide=.3)
    meong(11, 1, -15, pan=-.5); P("178021", 36, a=5.4, b=6.25, db=-14, pan=(-.4, .4), near=1, wide=.3); P("178021", 52, a=9.0, b=9.5, db=-15, pan=(.3, -.3), near=1)
    P("389620", 76, a=.3, b=1.3, db=-20, wide=.5, fin=.1, fout=.3); meong(118, 3, -19)
if v == "P":
    F.bed("145298", 4, 60, 4.0, 9.0, db=-31); F.bed("145298", 60, 72, 13.0, 17.0, db=-43); F.bed("145298", 72, 99, 14.0, 17.0, db=-40); F.bed("145298", 99, 148, 5.0, 9.0, db=-42)          # the shower: louder when we look at it
    F.bed("138073", 0, 148, 9.6, 13.9, db=-44); P("216878", 2, a=.97, b=1.35, db=-17, near=.5, pan=.3, fout=.1); P("195849", 11, hit=4.42, a=4.35, b=5.0, db=-12, pan=.6)          # squeak, the leaf hits the wall
    meong(13, 0, -17, pan=0)
    for i, f in enumerate([22, 30, 39, 47, 56]): a = [2.03, 4.15, 7.78, .03][i % 4]; P("382649", f, hit=a + .05, a=a, b=a + .28, db=-23 - (i == 4) * 3, near=.8, pan=(-.35 if i % 2 else .35), wide=.3)      # he dances: wet feet on the beat
    P("189678", 75, a=.2, b=.7, db=-17, near=.8, pan=.1)          # he has seen the cat: one foot slips back
    P("138073", 76, a=6.6, b=7.6, db=-20, near=1, pan=.2, wide=.2); meong(118, 3, -19)
if v == "W":   # a waterfall in a shower: one heavy bed that begins with a slap, duller inside its eye; his feet slip when the knees give way
    F.bed("406065", 0, 60, 2.0, 5.0, db=-31); F.bed("44880", 0, 60, 1.0, 4.0, db=-33); F.bed("406065", 60, 99, 6.0, 8.0, db=-32); F.bed("406065", 99, 148, 9.0, 12.0, db=-33)
    P("406665", 0, hit=.55, a=.52, b=1.1, db=-12, wide=.5); P("382649", 27, hit=4.15, a=4.10, b=4.6, db=-16, wide=.5, near=.8); P("189678", 43, a=.2, b=.8, db=-15, near=.8); P("382649", 44, hit=6.42, a=6.3, b=7.0, db=-13, wide=.4)
    meong(12, 0, -13, pan=-.4); meong(118, 3, -18)
F.save(f"out/hook_{v}_sfx.wav")
