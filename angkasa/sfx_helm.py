# python3 sfx_helm.py : real CC0 recordings on the frames of the helmet film (sources: sfx/SUMBER.txt)
import sys; sys.path.insert(0, "tools"); from foley import Foley
F = Foley(921); T = 890
# hook: lock, air that rushes out, gasp at the jerk of the line, boiling spit, burst
F.play("334683", 6, hit=.82, a=.78, b=1.2, db=-21); F.play("367125", 18, a=0, b=1.05, db=-24, fout=.45, shelf=2, wide=.6)
F.play("180005", 40, hit=.38, a=.28, b=.8, db=-14)
F.play("137229", 58, a=10.7, b=11.5, db=-19, fout=.1); F.play("16584", 97, hit=.34, a=.3, b=1.25, db=-10, fout=.35, shelf=2)
# mouth: the air leaves, the spit jumps up; the finger; the warm tongue
F.play("405407", 140, hit=.1, a=.08, b=.62, db=-22, fout=.2); F.play("353111", 151, a=1.0, b=1.9, db=-17, fout=.3)
F.play("137229", 187, a=8.2, b=8.7, db=-20, fout=.15, pan=-.3); F.play("137229", 252, a=5.0, b=5.85, db=-18, fout=.12)
# kitchen: steps, pot, lighter, flame, boiling
for k, (f, p) in enumerate([(280, -.3), (289, -.15), (298, 0)]): F.play("405114", f, db=-14, pan=p, rate=1 + .05 * (k % 2))
F.play("134816", 304, hit=.01, a=0, b=.55, db=-15); F.play("386380", 316, hit=.03, a=0, b=.6, db=-17, pan=-.15); F.play("353111", 332, a=3.0, b=3.75, db=-20, fout=.1, shelf=2)
# the flick, the line, gloves on the window
F.play("324529", 378, hit=.55, a=.52, b=.9, db=-13, pan=-.3); F.play("187136", 409, hit=.3, a=.22, b=.75, db=-17)
F.play("346692", 448, hit=.52, a=.46, b=.9, db=-16, shelf=6)
# time runs backward: the ring of the helmet lands on the collar, the lock; the deep breath; the helmet bumps into the ceiling
F.play("134816", 484, hit=.01, a=0, b=.4, db=-18, rate=.86); F.play("334683", 496, hit=.82, a=.78, b=1.2, db=-14, rate=.96); F.play("273979", 511, a=1.35, b=2.5, db=-27, fin=.06, fout=.12, shelf=3); F.play("346694", 554, hit=.52, a=.46, b=1.0, db=-13, shelf=3)
# lock open, helmet off, the air streams out of the suit, last puff, the chest jumps out, the glove presses it, the shoulder
F.play("334683", 579, hit=.82, a=.78, b=1.15, db=-15, rate=1.05); F.play("134816", 594, hit=.01, a=0, b=.3, db=-21, rate=1.1); F.play("367125", 597, a=0, b=1.6, db=-25, fout=.7, rate=.94, shelf=2, wide=.6); F.play("405407", 649, hit=.1, a=.08, b=.5, db=-25, fout=.2, rate=.9)
F.play("187136", 676, hit=.3, a=.22, b=.7, db=-13, rate=1.08); F.play("346695", 686, hit=.64, a=.58, b=.95, db=-20); F.play("235535", 691, hit=.3, a=.27, b=.5, db=-19, rate=.92)
# lungs stretch like rubber, two steps; the air hits the teeth, twice
F.play("235535", 724, hit=.3, a=.27, b=.46, db=-18); F.play("235535", 744, hit=.5, a=.48, b=.86, db=-20, rate=.9); F.play("346695", 786, hit=.64, a=.58, b=1.0, db=-13, shelf=7); F.play("346694", 804, hit=.52, a=.46, b=.95, db=-11, rate=1.05, shelf=6)
# shoulder, arm, belly, thigh, other arm; everything still, only three leaks
F.play("235535", 834, hit=.3, a=.27, b=.46, db=-21, rate=1.1, pan=.4); F.play("235535", 852, hit=.5, a=.48, b=.8, db=-16, rate=.85, pan=.4); F.play("235535", 861, hit=.3, a=.27, b=.5, db=-15, rate=.78); F.play("235535", 869, hit=.5, a=.48, b=.8, db=-16, rate=.95, pan=-.4)
F.play("405407", 879, hit=.1, a=.08, b=.42, db=-26, rate=1.2, pan=-.4, fout=.08)
# the whole body: burst, bones, the heavy thump under it; his breath on the glass goes over the loop
F.play("54012", T, hit=.05, a=.03, b=.75, db=-11); F.play("187136", T, hit=.3, a=.27, b=.9, db=-14, rate=.8); F.play("351422", T + 1, hit=1.71, a=1.66, b=2.25, db=-15, wide=.6); F.play("340984", 909, hit=.38, a=.3, b=.9, db=-20, shelf=2)
F.save("out/sfx.wav")
