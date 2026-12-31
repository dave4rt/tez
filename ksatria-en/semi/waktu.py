"""baru(old) -> new frame, lama(new) -> old frame; the same table as semi/waktu.ts"""
import re, os
_t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "waktu.ts")).read(); _b = re.sub(r"//.*", "", _t.split("T: number[][] =")[1].split("];\n")[0] + "]")
T = eval(_b); END = int(re.search(r"END = (\d+)", _t)[1])
_s = lambda j: (T[j + 1][1] - T[j][1]) / (T[j + 1][0] - T[j][0]); M = [1 if i in (0, len(T) - 1) else 2 * _s(i - 1) * _s(i) / (_s(i - 1) + _s(i)) for i in range(len(T))]
def lama(n):
    if n <= 0: return n
    if n >= END: return 1626 + n - END
    i = 0
    while i < len(T) - 2 and n > T[i + 1][0]: i += 1
    (x0, y0), (x1, y1) = T[i], T[i + 1]; h = x1 - x0; t = (n - x0) / h; a = t * t; b = a * t
    return y0 * (2 * b - 3 * a + 1) + M[i] * h * (b - 2 * a + t) + y1 * (3 * a - 2 * b) + M[i + 1] * h * (b - a)
def baru(o):
    if o <= 0: return o
    a, b = 0, END
    for _ in range(50):
        c = (a + b) / 2
        if lama(c) < o: a = c
        else: b = c
    return a
if __name__ == "__main__":
    import sys
    for q in sys.argv[1:]: print(q, "-> new", round(baru(float(q)), 1))
