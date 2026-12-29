# Every expression once, 12.6 s: only cloth that rustles when the body moves (real CC0 recording, sfx/SUMBER.txt) and a quiet room
import sys; sys.path.insert(0, "tools")
from foley import Foley
F = Foley(378); P = F.play; F.space("262660", "262659", wet=-21); F.bed("219247", 0, 378, 2, 14.6, db=-50, fade=.1)
for f, a, b, db, r in ((59, 2.95, 3.4, -32, 1), (89, 6.35, 6.7, -32, 1.05), (119, 11.3, 12.0, -28, .95), (153, 9.7, 10.2, -28, 1), (188, 4.15, 4.85, -20, 1.08), (214, 8.1, 8.8, -26, 1), (223, 12.6, 13.2, -21, .95), (258, 6.35, 6.9, -27, 1), (306, 4.2, 4.85, -20, 1), (333, 9.7, 10.2, -29, 1.06), (354, 11.3, 11.9, -27, 1)): P("208689", f, a=a, b=b, db=db, near=.8, wide=.25, rate=r, fin=.03, fout=.12)
F.save("out/sfx.wav")
