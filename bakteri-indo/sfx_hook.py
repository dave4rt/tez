# python3 sfx_hook.py A|B|C|D -> out/hook_<v>_sfx.wav. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action. 185 frames at 30 per second
import sys; sys.path.insert(0, "tools"); from foley import Foley
v = sys.argv[1]; F = Foley(185); P = F.play; F.space("262659", "262660", wet=-20); F.bed("219247", 0, 185, 1.0, 5.0, db=-50)
def plung(f): P("137028", f, hit=.41, a=.38, b=.80, db=-13, near=.8, wide=.3)                                   # the lump falls into the broth
def aduk(f0, f1): P("386425", f0, a=2.0, b=2.0 + (f1 - f0) / 30, db=-18, near=1, pan=(-.3, .2), fin=.08, fout=.15)   # broth goes round in the glass
def teguk(f): P("383742", f, hit=3.45, a=3.30, b=3.80, db=-14, near=.8, pan=-.1); P("383742", f + 9, hit=6.02, a=5.90, b=6.35, db=-14, near=.8, pan=-.1)   # two gulps
def karet(f, a, b, db=-18, **o): P("330247", f, a=a, b=b, db=db, near=.8, **o)                                  # rubber hose that rubs
if v == "A":
    karet(4, .75, 1.10, -16, pan=.2); karet(22, .90, 1.30, -16, pan=.2, rate=.92); P("423959", 48, a=1.0, b=1.75, db=-22, near=.8)
    P("347353", 84, hit=2.03, a=1.46, b=2.5, db=-12, pan=(.3, -.1), near=.6); P("148972", 85, hit=.19, a=.14, b=.5, db=-16, near=.8, rate=.95); P("142603", 93, hit=1.20, a=1.12, b=1.55, db=-19, near=.4, pan=-.5)
    plung(119); aduk(131, 156); teguk(167)
if v == "B":
    karet(4, .40, 1.20, -19, pan=.1, fin=.1); P("423959", 42, a=2.0, b=2.5, db=-23, near=.8)
    P("148972", 62, hit=.19, a=.14, b=.5, db=-27, near=.8); karet(80, .85, 1.1, -17); P("138073", 88, hit=6.95, a=6.80, b=7.5, db=-12, near=.9, wide=.4)
    plung(112); aduk(127, 155); teguk(167)
if v == "C":
    karet(8, .45, 1.15, -18, pan=.2, fin=.08); P("423959", 46, a=3.0, b=3.8, db=-21, near=.8)
    P("148972", 88, hit=.19, a=.14, b=.55, db=-15, near=.8, rate=.9); P("142603", 95, hit=1.73, a=1.66, b=2.0, db=-20, near=.4)
    plung(118); aduk(131, 156); teguk(167)
if v == "D":
    P("148972", 5, hit=.19, a=.14, b=.5, db=-20, near=.8, pan=.3); P("138073", 23, hit=6.95, a=6.80, b=7.35, db=-20, near=.9, pan=.3); P("167454", 41, a=1.0, b=1.60, db=-20, near=.8, pan=.2, fin=.06)   # two strokes of the hose, then the bubble swells and bursts (58)
    karet(70, .62, 1.06, -18, pan=(.2, .4), fin=.06); P("148972", 84, hit=.19, a=.14, b=.6, db=-18, near=.8, rate=.85, wide=.4, pan=.3)
    P("137028", 118, hit=.41, a=.38, b=.80, db=-19, near=.8, wide=.3); P("386425", 131, a=2.0, b=2.65, db=-22, near=1, pan=(-.3, .2), fin=.08, fout=.15); P("180148", 131, a=1.05, b=2.35, db=-21, near=.3, pan=-.6, fin=.15, fout=.3); teguk(167)
if v == "E":
    P("148972", 5, hit=.19, a=.14, b=.5, db=-20, near=.8, pan=.3); P("138073", 22, hit=6.95, a=6.80, b=7.35, db=-16, near=.9, pan=.2); P("148972", 42, hit=.19, a=.14, b=.5, db=-18, near=.8, rate=.92)
    karet(70, .62, 1.06, -18, pan=(.2, .4), fin=.06); P("148972", 84, hit=.19, a=.14, b=.6, db=-17, near=.8, rate=.85, wide=.4, pan=.3)
    P("137028", 108, hit=.41, a=.38, b=.80, db=-15, near=.8, wide=.3); P("386425", 127, a=2.0, b=2.75, db=-20, near=1, pan=(-.3, .2), fin=.08, fout=.15); teguk(167)
if v == "F":
    P("148972", 15, hit=.19, a=.14, b=.5, db=-20, near=.8, pan=.2); P("423959", 28, a=1.2, b=1.5, db=-20, near=.8, pan=.2); P("138073", 42, hit=6.95, a=6.80, b=7.35, db=-16, near=.9, pan=.1); P("423959", 58, a=1.0, b=1.8, db=-16, near=.8, pan=.1); P("148972", 84, hit=.19, a=.14, b=.6, db=-15, near=.8, rate=.85)
    P("137028", 108, hit=.41, a=.38, b=.80, db=-15, near=.8, wide=.3); P("386425", 127, a=2.0, b=2.75, db=-20, near=1, pan=(-.3, .2), fin=.08, fout=.15); teguk(167)
F.save(f"out/hook_{v}_sfx.wav")
