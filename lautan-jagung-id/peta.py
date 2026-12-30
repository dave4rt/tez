# peta.py: time map. Indonesian frame <-> frame of the English film, knot by knot on the words -> src/waktu.json ; warp(g), inv(f)
import json, os
K = [(0,0),(5,5),(15,15),(33,30),(44,40),(70,61),(91,82),(111,104),(149,150),(157,159),(165,166),(170,172),
 (188,194),(215,212),(227,227),(259,254),(272,264),(299,288),(331,318),(344,331),(361,348),(379,366),(408,390),(453,428),(473,454),(497,478),(510,491),(526,507),(535,517),
 (584,560),(598,578),(629,603),(643,618),(746,706),(768,733),(802,759),(834,786),(860,810),(889,835),(905,849),(940,884),(954,894),(988,937),(1003,957),(1040,992),(1082,1039),(1109,1066),(1141,1093),(1166,1115),(1182,1132),(1206,1158),(1222,1175),(1252,1204),(1298,1257),(1315,1273),(1340,1305),(1365,1324),(1388,1345),(1420,1386),(1432,1394),(1468,1424),(1480,1440),(1496,1456),(1536,1509),(1590,1575),(1610,1601),(1651,1634),(1686,1665),(1700,1682),(1722,1710),(1747,1737),(1785,1784),(1787,1786),(1812,1810),(1829,1826),(1850,1847),(1873,1868),(1919,1868),(1941,1890),(1952,1900),(1964,1904),(1993,1945),(2008,1965),(2028,1990),(2049,2005)]
END_EN = 2018
def end_id():
    import wave; w = wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public/voice.wav")); return round(w.getnframes() / w.getframerate() * 30)
END = end_id(); K = K + [(END, END_EN)]
def lin(g):
    if g <= 0: return 0.
    for (a, x), (b, y) in zip(K, K[1:]):
        if g <= b: return x + (y - x) * (g - a) / (b - a)
    return float(K[-1][1])
def warp(g): r = min(3, g, END - g); return sum(lin(g + r * i / 6) for i in range(-6, 7)) / 13
W = [round(warp(g), 3) for g in range(END + 1)]
def inv(f, akhir=False):   # first Indonesian frame that shows English frame f
    return next((g for g in range(END + 1) if W[g] >= f - .001), END)
if __name__ == "__main__":
    json.dump(W, open("src/waktu.json", "w")); d = [b - a for a, b in zip(W, W[1:])]; print("END", END, "speed", round(min(d), 2), round(max(d), 2)); print([(g, round(x, 2)) for g, x in enumerate(d) if x > 1.42 or x < .55])
    for a, b in zip(K, K[1:]): s = (b[1] - a[1]) / (b[0] - a[0]); print(f"{a[0]}-{b[0]}: {s:.2f}", end="  ")
