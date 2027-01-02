# sounds of src/WalkTest.tsx (4 s): only his sneakers on the wooden floor, five different recorded steps in turn, each on the frame in which the foot lands (WALK.steps). Run in the project folder: python3 sfx_walk.py
import sys; sys.path.insert(0, "tools")
from foley import Foley
STEPS = [1, 12, 24, 35, 47, 58, 70, 81, 93]          # printed as LANGKAH by the scene; the last one is the foot that closes the walk
CLIP = [(.06, .0, .42), (2.34, 2.30, 2.76), (.97, .93, 1.42), (3.45, 3.41, 3.88), (4.53, 4.48, 5.05)]   # hit, from, to in 405114: five single steps, 100 dB of silence between them
F = Foley(120)
for n, f in enumerate(STEPS):
    hit, a, b = CLIP[n % 5]; F.play("405114", f, hit=hit, a=a, b=b, db=-13 + (1.5 if n == 8 else 0) + .8 * (n % 2), pan=-.16 if n % 2 else .16, wide=.25, shelf=5, near=.8, room=-99, rate=(1, 1.04, .97, 1.02, .99)[n % 5])
F.save("out/sfx.wav")
