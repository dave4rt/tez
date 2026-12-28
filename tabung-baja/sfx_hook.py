# python3 sfx_hook.py A|B|C|D -> out/hook_<v>_sfx.wav. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action. 190 frames at 30 per second
import sys; sys.path.insert(0, "tools"); from foley import Foley
v = sys.argv[1]; F = Foley(190); P = F.play; F.space("262659", "262660", wet=-17); F.bed("219247", 0, 190, 1.0, 5.0, db=-48)
def takik(f, db=-12, pan=.3, rate=1.): P("334683", f, hit=.82, a=.78, b=1.3, db=db, near=.6, pan=pan, rate=rate)      # lever falls into its next notch
def balik(f, pan=.3): P("214232", f, hit=1.52, a=1.46, b=2.3, db=-10, near=.5, pan=pan)                                # lever slams back: door locked
def desis(f, pan=.2, db=-24): P("234782", f, a=.3, b=1.3, db=db, near=.4, pan=pan, fin=.05, fout=.3)                    # air squeezes at the seal
def tepuk(f, db=-17, rate=1., pan=0.): P("146977", f, hit=.165, a=.13, b=.4, db=db, near=.7, rate=rate, pan=pan)        # palm or face against thick glass
if v == "A":
    tepuk(3, -14, 1.1, .3); tepuk(18, -13, .95, .3); takik(27); [tepuk(f, -19, r, p) for f, r, p in ((48, 1.05, -.4), (57, .9, .4), (66, 1.15, 0))]; takik(82, -13, rate=.92); desis(86); balik(126); P("330247", 131, a=.75, b=1.25, db=-19, near=.8, fin=.04)
if v == "B":
    takik(27, -12, -.2); [tepuk(f, -20, r, p) for f, r, p in ((48, .9, .4), (57, 1.05, -.4), (66, .95, 0))]; takik(82, -11, -.2, .9); desis(86, -.2); balik(127, -.2)
    P("346692", 137, hit=None, a=0, b=.7, db=-13, near=.5); P("346694", 141, a=0, b=.6, db=-17, near=.5, pan=.3)
if v == "C":
    takik(27); [tepuk(f, -20, r, p) for f, r, p in ((47, 1.05, .1), (55, .9, .3), (63, 1.15, .45), (71, 1., .6))]; [P("249931", f, a=0, b=.3, db=-17, near=.8, pan=p) for f, p in ((86, .1), (96, .3), (106, .45), (116, .6))]; balik(126, -.2)
if v == "D":
    takik(5, -14, .25); takik(16, -13, .25, .93); balik(27, .2); P("48980", 33, hit=.12, a=.03, b=1.0, db=-8, near=.5, pan=-.35); P("234782", 32, a=.55, b=1.3, db=-16, near=.4, wide=.6, fin=.01, fout=.4)
    # each man groans as he goes limp, then his own thud. Every thud = a bright knock (heard on a phone) on top of a recorded body fall
    P("128227", 80, a=1.18, b=1.6, db=-3, near=.3, pan=-.4); P("399626", 86, a=.5, b=.95, db=-9, near=.3, pan=.4); P("128227", 90, a=2.17, b=2.55, db=-11, near=.3, pan=-.15, rate=.88); P("128227", 94, a=8.62, b=9.15, db=-9, near=.3, pan=.2, rate=.94)
    for f, h, r, d, p, id2, h2 in ((87, .38, 1.12, -7, -.35, "346692", .5), (92, .38, .88, -7, .25, "346694", .48), (95, .7, .95, -6, -.15, "346693", .88), (98, .7, 1.15, -6, .35, "346695", .65)):
        P("187136", f, hit=h, a=h - .03, b=h + .27, db=d, near=.5, pan=p, rate=r); P(id2, f, hit=h2, a=h2 - .06, b=h2 + .4, db=d - 1, near=.6, pan=p, shelf=6)
F.save(f"out/hook_{v}_sfx.wav")
