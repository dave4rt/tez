import sys; sys.path.insert(0, "tools")
from foley import Foley
from peta import inv
F = Foley(2062); R = [("tombol", 5, 14), ("kerak jatuh", 40, 56), ("gembok", 215, 226), ("kerak pecah", 390, 404), ("jari tutup", 540, 550), ("batang masuk", 562, 572), ("batang bengkok", 584, 600), ("batang jatuh", 614, 626), ("muatan jatuh", 683, 695), ("gembok lepas", 863, 872), ("truk dorong", 956, 990), ("rem", 993, 1008), ("selongsong", 1024, 1032), ("sentil gembok", 1066, 1074), ("bunyi tembok", 1660, 1670), ("tombol 2", 1158, 1168), ("mesin", 1186, 1204), ("pecah besar", 1305, 1320), ("teriak", 1458, 1480), ("gumpalan", 1497, 1508), ("mesin luar", 1520, 1570), ("tombol merah", 1710, 1718), ("tangga", 1735, 1780), ("tarik", 1825, 1845), ("jagung", 1992, 2012)]
F.phone("out/voice_loud.wav", [(n, inv(a), inv(b)) for n, a, b in R])
