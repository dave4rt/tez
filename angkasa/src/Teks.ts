import type { Word } from "./kit";
/** captions: one phrase each, never over a cut: [number of words, text] in the order of the narration */
export const lines = (words: Word[], L: [number, string][]): [number, number, string][] => { const out: [number, number, string][] = []; let i = 0; for (const [n, t] of L) { if (!words[i + n - 1]) break; out.push([words[i].s * 30, words[i + n - 1].e * 30 + 8, t]); i += n; } return out.map((q, j) => [q[0], Math.min(q[1], out[j + 1]?.[0] ?? q[1]), q[2]]); };
