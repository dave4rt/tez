// Smooth values through key frames: for poses, cameras, doors, fire. Never overshoots a key and never stops at a key it only passes.
/** rows = [frame, value, value...]. loop = length of the film: the end then flows into the beginning (last key + first key are neighbours) */
export const track = (K: number[][], f: number, loop = 0): number[] => {
  let R = K; if (loop) { R = [...K.slice(-2).map((r) => [r[0] - loop, ...r.slice(1)]), ...K, ...K.slice(0, 2).map((r) => [r[0] + loop, ...r.slice(1)])]; R = R.filter((r, i) => !i || r[0] > R[i - 1][0]); }
  if (f <= R[0][0]) return R[0].slice(1); if (f >= R[R.length - 1][0]) return R[R.length - 1].slice(1);
  const i = R.findIndex((r) => r[0] > f) - 1, h = R[i + 1][0] - R[i][0], t = (f - R[i][0]) / h, t2 = t * t, t3 = t2 * t;
  return R[i].slice(1).map((y0, j) => { const c = j + 1, y1 = R[i + 1][c], slope = (k: number) => { if (k <= 0 || k >= R.length - 1) return 0; const a = R[k][0] - R[k - 1][0], b = R[k + 1][0] - R[k][0], p = (R[k][c] - R[k - 1][c]) / a, q = (R[k + 1][c] - R[k][c]) / b; return p * q <= 0 ? 0 : (3 * (a + b)) / ((2 * b + a) / p + (b + 2 * a) / q); };
    return (2 * t3 - 3 * t2 + 1) * y0 + (t3 - 2 * t2 + t) * h * slope(i) + (-2 * t3 + 3 * t2) * y1 + (t3 - t2) * h * slope(i + 1); });
};
/** sine that fits a whole number of times into the film, so that the loop has no jump. speed in rad/s */
export const osc = (f: number, loop: number, speed: number, phase = 0, fps = 30) => Math.sin((2 * Math.PI * Math.max(1, Math.round((speed * loop) / fps / 2 / Math.PI)) * f) / loop + phase);
