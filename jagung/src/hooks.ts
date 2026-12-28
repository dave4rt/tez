// Nine opening pictures with their camera, ready to use. What they are for and what was learned from 48 strong first frames: reference/HOOK.md
// const SHOTS = [...hookShots("contact", { thing: [0.1, 0.95, 0.5], hero: [0, 1.6, 0], hit: 10, to: 70 }), ...the story];   film() needs a `room` box that holds the lens
import { CamKey, Shot } from "./camera";
type V = [number, number, number];
export type HookKind = "contact" | "attack" | "behind" | "rush" | "split" | "giant" | "through" | "relay" | "chase";
/** thing = where tool, hand, jaw or wave meets the thing (attack: the attacker's face at the hit; behind: what goes wrong in his back; chase: the mouth of what fires; split: a point on the water or ground line). hero = middle of his head.
 *  hit = frame of the first blow (8-14), blow2 = frame of the bigger one (about 45), to = last frame of the hook shot + 1, side = 1 lens from screen right, -1 from the left */
export type HookSpec = { thing: V; hero: V; hit?: number; blow2?: number; to?: number; side?: 1 | -1 };
const D = 180 / Math.PI, mix = (a: V, b: V, k: number): V => [0, 1, 2].map((i) => a[i] + (b[i] - a[i]) * k) as V, len = (a: V, b: V) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), from = (at: V, cam: V) => Math.atan2(cam[0] - at[0], cam[2] - at[2]) * D;
export const hookShots = (kind: HookKind, { thing: T, hero: H, hit = 10, blow2 = 45, to = 75, side: s = 1 }: HookSpec): Shot[] => {
  const body: V = [H[0], H[1] - 0.5, H[2]], k = (f: number, at: V, dist: number, yaw: number, pitch: number, fov = 50, roll = 0): CamKey => [f, ...at, dist, yaw, pitch, fov, roll], out = Math.max(hit + 18, blow2 - 9), kicks: [number, number][] = [[hit, 0.07], [blow2, 0.08]], shakes: [number, number][] = [[hit, 0.02], [blow2, 0.03]];
  const take = (keys: CamKey[], needs: "face" | "body" | "none" = "face", a = 0, b = to): Shot => ({ from: a, to: b, move: "path", at: T, dist: 1, keys, needs, kicks: kicks.filter(([f]) => f >= a && f < b), shakes: shakes.filter(([f]) => f >= a && f < b) }), w = len(T, H);
  switch (kind) {
    // the tool is a hand's breadth from the thing, his face right behind it in the same picture. After the blow the lens jumps back: who, where, what it did to him
    case "contact": { const a = mix(T, H, 0.46), d = 0.55 + 1.05 * w; return [take([k(0, a, d * 1.08, 20 * s, 7, 56), k(hit - 1, a, d * 0.95, 18 * s, 6, 56), k(hit + 9, a, d * 0.9, 16 * s, 5, 56), k(out, body, 2.15, 9 * s, 3, 56), k(to, body, 1.85, 6 * s, 3, 56)])]; }
    // over his shoulder: the attacker comes straight at the lens. Cut on the blow to his face, the attacker's edge still in front
    case "attack": { const y = from(T, H), c = mix(T, H, 0.3), r = mix(H, body, 0.3); return [take([k(0, c, w * 0.7 + 1.5, y + 12 * s, 7, 54, 4 * s), k(hit + 3, c, w * 0.7 + 1.2, y + 10 * s, 6, 54, 7 * s)], "none", 0, hit + 3), take([k(hit + 3, r, 1.45, from(H, T) - 24 * s, -5, 52, -5 * s), k(to, r, 1.2, from(H, T) - 14 * s, -2, 52)], "face", hit + 3)]; }
    // he is busy in front and the face is large; the real cause works in his back, whole, and BELONGS to that place. It reaches him at blow2
    case "behind": { const a: V = [H[0] * 0.8 + T[0] * 0.2, H[1] - 0.24, H[2]]; return [take([k(0, a, 1.75, 6 * s, 2, 56), k(blow2 - 8, a, 1.5, 3 * s, 2, 56), k(blow2 + 10, body, 2.0, 0, 6, 56), k(to, body, 1.75, 0, 6, 56)])]; }
    // the lens races along a row of things or people (corridor, table, street) and stops where his hand is about to do it. 12 frames or more, then calm
    case "rush": { const a = mix(T, H, 0.5); return [take([k(0, a, 3.5, 0, 2, 72), k(3, a, 3.1, 0, 2, 70), k(15, a, 1.35, 10 * s, 4, 56), k(out, a, 1.2, 12 * s, 4, 54), k(to, body, 1.75, 8 * s, 3, 54)])]; }
    // half above, half below the line (water, ground, floor, skin): the blow starts above and is felt below. Then the lens follows it down
    case "split": { const a: V = [T[0], T[1] + 0.12, T[2]], b: V = [T[0], T[1] - 0.42, T[2]]; return [take([k(0, a, 2.35, 5 * s, 0, 58), k(hit + 12, a, 2.05, 3 * s, 0, 58), k(blow2, b, 1.55, -4 * s, 2, 56), k(to, b, 1.4, -7 * s, 2, 56)], "body")]; }
    // the thing is huge in front of the lens, he is small but his face is free beside it, seen from the ground (the lens stands on the other side than the thing)
    case "giant": { const a = mix(T, H, 0.55), q = T[0] === H[0] ? s : -Math.sign(T[0] - H[0]); return [take([k(0, a, 0.75 + w * 0.62, 15 * q, -15, 74), k(out, a, 0.62 + w * 0.6, 19 * q, -14, 72), k(to, body, 1.9, 16 * q, -6, 58)], "body")]; }
    // the lens runs from him to his hand on the thing, stays for the grip, and rides up with the hand to his face: he eats it, smells it, gets it in the eye. Three things in 1.5 s, one take
    case "relay": { const a = mix(H, T, 0.42), h: V = [H[0], H[1] - 0.07, H[2]]; return [take([k(0, a, 1.75, 16 * s, 5, 54), k(2, a, 1.72, 16 * s, 5, 54), k(hit + 3, T, 0.8, 10 * s, 14, 50), k(blow2 - 16, T, 0.72, 7 * s, 13, 50), k(blow2 - 4, h, 1.0, 14 * s, 1, 50), k(blow2 + 14, h, 0.92, 11 * s, 1, 50), k(blow2 + 26, body, 1.7, 7 * s, 3, 54), k(to, body, 1.64, 6 * s, 3, 54)])]; }
    // it goes off in the first frames, big and from the side; the lens slides along the flight until he stands there with his face, and dives after the thing that flies on slowly
    case "chase": { const c: V = [H[0], H[1] - 0.22, H[2]], y = from(T, H) - 90 * s, a = mix(T, c, -0.07), m = mix(T, c, 0.82), e = mix(T, c, 0.92); return [take([k(0, a, 0.95, y, 3, 50), k(3, a, 0.93, y, 3, 50), k(hit + 13, m, 1.0 + w * 0.68, y, 2, 52), k(blow2 - 11, m, 0.93 + w * 0.66, y - 3 * s, 2, 52), k(blow2 + 1, e, 1.02, y - 12 * s, 0, 50), k(to, e, 0.94, y - 16 * s, 0, 50)], "none")]; }
    // seen through a hole that belongs to the place (bars, pipe, leaves, keyhole); the lens passes it on the way to his hand. Nothing solid may be in the way, hide the frame when it is behind the lens
    default: { const a = mix(T, H, 0.5); return [take([k(0, a, 3.0, 4 * s, 1, 38), k(hit, a, 2.6, 4 * s, 1, 40), k(hit + 14, a, 1.25, 11 * s, 4, 56), k(to, a, 1.1, 14 * s, 4, 54)])]; }
  }
};
