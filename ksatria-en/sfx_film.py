# python3 sfx_film.py : real CC0 recordings on the frames of the whole film -> out/sfx.wav, then mix.py -> out/mix.wav (voice + effects)
# user, 31 Dec 2026: the fence sounds like a wooden FENCE that is smashed, every hit on armour, shield or lance like struck METAL, satisfying
import sys, subprocess; sys.path.insert(0, "tools"); from foley import Foley
sys.path.insert(0, "semi"); from waktu import baru, END   # every number below is a frame of the OLD (Indonesian) clock; P() puts it on the new one
F = Foley(END); P = lambda k, f, **o: F.play(k, float(baru(f)), **{**o, 'db': o['db'] - (3 if f > 163 and o['db'] > -17.5 else 0)})
def pagar(f, db=-8, p=0): P("401041", f, hit=.27, a=.2, b=1.0, db=db, pan=p, wide=.6, shelf=4); P("349265", f, hit=.37, a=.33, b=1.1, db=db - 1, pan=p, wide=.6); P("109359", f, hit=1.1, a=1.06, b=1.6, db=db - 3, pan=p); P("349266", f + 4, hit=.4, a=.35, b=1.0, db=db - 7, pan=.4)
LG = [("319529", .012, 0, 1.6, 1), ("386111", .01, 0, 1.0, 1), ("321889", .3, .28, 1.3, .95), ("386108", .02, 0, .9, 1.1), ("319529", .012, 0, 1.2, .88), ("321889", 2.6, 2.58, 3.5, 1.06), ("182821", 1.55, 1.52, 2.4, 1.0), ("386111", .01, 0, .9, 1.14)]
def logam(f, i=0, db=-10, p=0, pj=1): k, h, a, b, r = LG[i % 8]; P(k, f, hit=h, a=a, b=a + (b - a) * pj, db=db, pan=p, rate=r, fout=.25, wide=.35, shelf=2)
def kayu(f, db=-14, p=0, i=0): k, h, a, b = [("183453", .12, .05, .6), ("144890", 1.15, 1.05, 1.6), ("183450", 1.35, 1.3, 1.8), ("349264", .43, .4, 1.0)][i]; P(k, f, hit=h, a=a, b=b, db=db, pan=p)
def lari(f, f2, db=-20, a=.6, rate=1, lp=0): P("175356", f, a=a, b=a + (float(baru(f2)) - float(baru(f))) / 30 * rate, db=db, rate=rate, fin=.06, fout=.25, wide=.5, lp=lp)
def lumpur(f, i=0, db=-18, p=0, rate=1): a, b = [(0, .3), (.93, 1.27), (1.97, 2.47), (3.12, 3.38), (3.85, 4.27), (4.95, 5.5)][i]; P("30934", f, hit=a + .03, a=a, b=b, db=db, pan=p, rate=rate, lp=5000)
def jatuh(f, db=-12, p=0, k="346692", h=.5): P(k, f, hit=h, a=h - .04, b=h + .4, db=db, pan=p, wide=.4)
ring = lambda f, a, b, db=-19, p=0, rate=1: P("149024", f, a=a, b=b, db=db, fin=.04, fout=.3, pan=p, rate=rate, near=.3)
dengus = lambda f, i=0, db=-20, p=0: P("397236", f, a=[.4, 1.9][i], b=[.9, 2.4][i], db=db, pan=p)
# hook
lari(0, 18, -21); pagar(17, -9); lari(29, 58, a=1.6); kayu(31, -17, .3, 3); logam(47, 1, -19, -.1, .6); lari(58, 87, -22, a=2.4, rate=.8); logam(88, 0, -9, .1); kayu(88, -13, 0, 0); logam(91, 3, -16, .3); ring(109, 3.45, 4.9, -22, .3); lari(108, 158, -25, a=3.4, rate=.8); P("146977", 150, a=0, b=.5, db=-14)
# morning: mallet, stake torn out, blow into the empty hole, whirl, fall, hand shake, lances, bet
P("154465", 178, hit=.12, a=.08, b=.6, db=-11); P("154465", 192, hit=.8, a=.76, b=1.4, db=-10); P("401041", 217, hit=3.6, a=3.52, b=4.1, db=-17, pan=.3, shelf=3); lumpur(224, 4, -17); lumpur(241, 1, -20, .2); lumpur(262, 0, -22, -.3); lumpur(278, 1, -21, .4, 1.1); lumpur(292, 0, -21, -.4, 1.15); lumpur(303, 1, -20, .3, 1.2); jatuh(322.5, -13, .3, "346694", .2); lumpur(323, 2, -17, -.3); lumpur(336, 4, -16); jatuh(337, -16); logam(352, 6, -23, 0, .4); lumpur(353, 0, -19); kayu(369, -13, .3, 1); kayu(371, -15, -.3, 0); kayu(396, -19, -.2, 1); kayu(413, -18, .2, 3); kayu(430, -10, 0, 0); kayu(431, -14, .1, 2); jatuh(452, -20, .3, "346695", .2); lumpur(452, 4, -18, .3)
# sick room
P("401041", 500, hit=3.6, a=3.52, b=4.2, db=-19, pan=-.3, shelf=3); logam(521, 6, -24, -.1, .5); jatuh(565, -13, 0, "346694", .2); logam(565.5, 5, -16, -.2); logam(573, 7, -18, 0, .5); logam(628, 4, -20, -.1); lari(644, 660, -21, a=.6)
# he takes the ground
lari(660, 678, -20, a=1.0); kayu(678, -13, 0, 1); lumpur(679, 4, -17); P("154465", 702, hit=2.75, a=2.7, b=3.3, db=-13, rate=.9); P("389170", 716, a=0, b=.8, db=-25, wide=.5); ring(728, 3.45, 5.0, -25, .1, 1.1); logam(756, 6, -23, .1, .5); dengus(768, 1, -18, .3); logam(776, 7, -21, .1, .4); logam(790, 3, -16, .1, .5); logam(808, 0, -8); lumpur(812, 0, -22, -.2)
# grey horse
lari(812, 829, -21, a=2.2); kayu(830, -8, 0, 0); P("109359", 830, hit=1.1, a=1.06, b=1.6, db=-9); P("172622", 832, a=.1, b=.35, db=-17); lari(838, 872, -21, a=.8); logam(862, 7, -20, -.2, .4); ring(888, 3.45, 5.4, -15); P("401041", 936, hit=.27, a=.2, b=.9, db=-12, shelf=4); lumpur(937, 5, -18); logam(964.5, 2, -11); logam(981, 1, -13, .1, .5); logam(993, 7, -12, .1, .5); logam(1005, 1, -11, .1, .5); logam(1023, 0, -9)
# charge
lari(1066, 1172, -19, a=.3); lumpur(1107, 3, -17); logam(1174.5, 5, -13); kayu(1174.5, -12, 0, 0); kayu(1177, -17, .3, 1); lari(1186, 1197, -23, a=2.0); logam(1198.5, 2, -11, -.1); kayu(1199, -13, -.2, 0); lari(1209, 1221, -23, a=1.2); logam(1222.5, 3, -13, .1); kayu(1223, -12, .1, 1); lari(1233, 1247, -22, a=2.6); logam(1248, 0, -5); kayu(1249, -13, 0, 0); ring(1272, 3.45, 4.7, -23, .4, .95)
jatuh(1318.5, -12); logam(1319, 4, -14); lumpur(1319, 4, -14); lumpur(1344, 1, -14); logam(1345, 6, -21, 0, .4); lumpur(1377, 2, -14, .1); logam(1378, 6, -22, .1, .4); logam(1407, 5, -21, .1, .5); jatuh(1416, -18, 0, "346695", .2); lumpur(1417, 3, -18)
# at home, he is still ill
P("383781", 1431, a=2.18, b=2.45, db=-16, near=.4); P("383781", 1441, a=2.53, b=2.72, db=-16, near=.4); P("383781", 1452, a=1.99, b=2.14, db=-16, near=.4, rate=.95); P("383781", 1462, a=3.23, b=3.42, db=-18, near=.4); jatuh(1498, -26, .3, "346695", .2)
# the end
P("154465", 1533, hit=.8, a=.76, b=1.4, db=-9); lumpur(1534, 0, -18); logam(1562, 7, -23, .2, .4); logam(1599, 1, -20, 0, .7); logam(1614, 3, -19, 0, .6); lari(1616, 1626, -22, a=.2)
F.save("out/sfx.wav")
print(subprocess.run(["python3", "tools/mix.py", "public/voice.wav", "out/sfx.wav", "15.5"], capture_output=True, text=True).stdout[-900:])
W = lambda a, b: (int(baru(a)), int(baru(a)) + b - a)
print("phone test, effect minus voice"); F.phone("out/voice_master.wav" if __import__("os").path.exists("out/voice_master.wav") else "public/voice.wav", [("fence", *W(16, 24)), ("hit shield", *W(87, 96)), ("mallet 1", *W(177, 185)), ("mallet 2", *W(191, 199)), ("empty hole", *W(223, 231)), ("they fall", *W(318, 326)), ("into the mud", *W(335, 343)), ("lance torn", *W(429, 437)), ("lance in mud", *W(451, 460)), ("helmet rolls", *W(565, 574)), ("helmet off lance", *W(789, 797)), ("helmet lands", *W(807, 816)), ("banner bursts", *W(829, 838)), ("helmets touch", *W(963, 971)), ("knock", *W(980, 989)), ("shield", *W(1022, 1031)), ("lances", *W(1174, 1183)), ("blue shield", *W(1198, 1206)), ("red shield", *W(1222, 1230)), ("breastplate", *W(1247, 1257)), ("he falls", *W(1318, 1328)), ("boot", *W(1343, 1351)), ("cough", *W(1431, 1445)), ("stake again", *W(1532, 1541)), ("helmet off", *W(1598, 1606)), ("helmet on", *W(1613, 1622))])
