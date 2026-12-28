// Performances for the character and for objects. The action carries the shot; the camera only makes sure it is seen.
import * as THREE from "three";
import type { Character, Face } from "./kit";
export type V = [number, number, number];
/** hip = world position of the pelvis (standing 0.95 m), turn = body rotation about the pelvis (x: -90° lies on the back, y: heading), rad */
export type Pose = { hip: V; turn: V; rot: Record<string, V>; aim: Record<string, V>; face: Face; /** filled in by reach() in body.ts */ quat?: Record<string, THREE.Quaternion>; /** 0 flat, 0.25 relaxed (default), 1 fist */ grip?: { L?: number; R?: number; /** the thumb alone */ TL?: number; TR?: number; /** the index finger alone */ IL?: number; IR?: number } };
const c01 = (x: number) => Math.max(0, Math.min(1, x)), sm = (x: number) => { x = c01(x); return x * x * (3 - 2 * x); }, mix = (a: number, b: number, k: number) => a + (b - a) * k;
export const mv = (a: V, b: V, k: number): V => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
/** 0 -> 1 with a wind-up below 0 and an overshoot: gives a move weight */
export const snap = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x < 0.25 ? -0.14 * Math.sin((x / 0.25) * Math.PI) : 1 - Math.exp(-7 * (x - 0.25)) * Math.cos(9 * (x - 0.25)));
const STAND: Pose = { hip: [0, 0.95, 0], turn: [0, 0, 0], face: "flat", rot: { spine: [0, 0, 0], chest: [0, 0, 0], neck: [0, 0, 0], head: [0, 0, 0] },
  aim: { uparmL: [0.22, -0.96, 0.08], loarmL: [0.08, -0.95, 0.3], uparmR: [-0.22, -0.96, 0.08], loarmR: [-0.08, -0.95, 0.3], uplegL: [0.1, -1, 0.02], lolegL: [0.03, -1, -0.02], uplegR: [-0.1, -1, 0.02], lolegR: [-0.03, -1, -0.02] } };
type Part = { hip?: V; turn?: V; face?: Face; rot?: Record<string, V>; aim?: Record<string, V> };
/** t = seconds since the cue, p = where he stands (hip) */
export type Act = (t: number, p: V) => Part;
const breathe = (t: number): Part => ({ rot: { chest: [0.02 * Math.sin(t * 2.4), 0, 0.012 * Math.sin(t * 1.3)], head: [0.02 * Math.sin(t * 1.9), 0.04 * Math.sin(t * 1.1), 0] } });
export const A = {
  idle: (): Act => (t) => breathe(t),
  /** both hands talk, body follows */
  talk: (): Act => (t) => { const g = Math.sin(t * 6.5), h = Math.sin(t * 4.1 + 1); return { rot: { chest: [0.04, 0.09 * h, 0.03 * g], head: [0.05 + 0.05 * g, 0.12 * h, 0.05 * g] }, aim: { uparmL: [0.4, -0.85, 0.3], loarmL: [-0.15 + 0.2 * g, 0.25 + 0.3 * h, 0.9], uparmR: [-0.4, -0.85, 0.3], loarmR: [0.15 + 0.2 * h, 0.35 - 0.3 * g, 0.85] } }; },
  /** point with one arm in a direction (body space) while leaning that way */
  point: (dir: V, side: "L" | "R" = "R", face: Face = "flat"): Act => (t) => { const k = snap(t / 0.4), s = side === "L" ? 1 : -1; return { face, rot: { spine: [0.05 * k, 0, -0.12 * s * k], chest: [0.06 * k, 0.15 * s * k, -0.1 * s * k], head: [0.03, -0.12 * s * k, 0.1 * s * k + 0.03 * Math.sin(t * 5)] }, aim: { ["uparm" + side]: mv([0.22 * s, -0.96, 0.08], dir, k), ["loarm" + side]: mv([0.08 * s, -0.95, 0.3], dir, k) } }; },
  /** "stop!": both palms at the lens, head shaking */
  stop: (): Act => (t) => { const k = snap(t / 0.35); return { face: "sulk", rot: { chest: [0.08 * k, 0, 0], head: [0.06, 0.28 * Math.sin(t * 15) * Math.exp(-t * 0.8), 0] }, aim: { uparmL: mv([0.22, -0.96, 0.08], [0.35, -0.35, 0.85], k), loarmL: mv([0.08, -0.95, 0.3], [-0.1, 0.75, 0.65], k), uparmR: mv([-0.22, -0.96, 0.08], [-0.35, -0.35, 0.85], k), loarmR: mv([-0.08, -0.95, 0.3], [0.1, 0.75, 0.65], k) } }; },
  shrug: (): Act => (t) => { const k = snap(t / 0.4); return { face: "side", rot: { head: [0, 0, 0.22 * k], clavL: [0, 0, 0.25 * k], clavR: [0, 0, -0.25 * k] }, aim: { uparmL: mv([0.22, -0.96, 0.08], [0.55, -0.8, 0.2], k), loarmL: mv([0.08, -0.95, 0.3], [0.75, 0.35, 0.5], k), uparmR: mv([-0.22, -0.96, 0.08], [-0.55, -0.8, 0.2], k), loarmR: mv([-0.08, -0.95, 0.3], [-0.75, 0.35, 0.5], k) } }; },
  /** jumps back from something and shields himself */
  flinch: (from: V = [0, 0, 1]): Act => (t, p) => { const k = snap(t / 0.3), h = 0.16 * Math.sin(Math.PI * c01(t / 0.3)); return { face: "sulk", hip: [p[0] - 0.35 * from[0] * k, p[1] + h - 0.06 * c01(k), p[2] - 0.35 * from[2] * k], rot: { spine: [-0.22 * k, 0, 0], head: [0.1, 0.05 * Math.sin(t * 40) * Math.exp(-t * 2), 0] }, aim: { uparmL: [0.6, -0.1, 0.75], loarmL: [-0.5, 0.75, 0.4], uparmR: [-0.6, -0.1, 0.75], loarmR: [0.5, 0.75, 0.4], uplegL: [0.22, -0.95, 0.25], uplegR: [-0.22, -0.95, -0.05] } }; },
  /** pushed sideways by a blast or a bump: slides `d` metres along dir, leans, catches his balance, straightens up. Feet stay on the floor, so it is easy to read */
  shove: (dir: V, d = 0.22, face: Face = "flat"): Act => (t, p) => { const k = 1 - Math.exp(-7 * t), l = Math.exp(-3.2 * t) * Math.sin(Math.min(Math.PI, t * 9 + 0.5)), s = dir[0]; return { face, hip: [p[0] + dir[0] * d * k, p[1] - 0.03 * l, p[2] + dir[2] * d * k], rot: { spine: [-0.1 * dir[2] * l, 0, -0.22 * s * l], chest: [0, 0, -0.16 * s * l], head: [0, 0, 0.2 * s * l] }, aim: { uparmL: mv([0.22, -0.96, 0.08], [0.85, -0.45, 0.15], l), loarmL: mv([0.08, -0.95, 0.3], [0.8, 0.1, 0.35], l), uparmR: mv([-0.22, -0.96, 0.08], [-0.85, -0.45, 0.15], l), loarmR: mv([-0.08, -0.95, 0.3], [-0.8, 0.1, 0.35], l), uplegL: mv([0.1, -1, 0.02], [0.24, -0.95, 0.05], l), uplegR: mv([-0.1, -1, 0.02], [-0.24, -0.95, 0.05], l) } }; },
  /** slow, unimpressed head turn (yaw + = to his left, screen right) with a side-eye */
  glance: (yaw = 0.45, tilt = 0.06): Act => (t) => { const k = sm(t / 0.45); return { face: k > 0.3 ? (yaw > 0 ? "side2" : "side") : "flat", rot: { chest: [0.015 * Math.sin(t * 2.4), 0.15 * yaw * k, 0], neck: [0, 0.35 * yaw * k, 0], head: [tilt * k, 0.65 * yaw * k, 0] } }; },
  tremble: (face: Face = "sulk"): Act => (t) => ({ face, rot: { chest: [0, 0.03 * Math.sin(t * 47), 0.02 * Math.sin(t * 53)], head: [0, 0.05 * Math.sin(t * 50), 0.03 * Math.sin(t * 43)] } }),
  jump: (h = 0.35, d = 0.5): Act => (t, p) => { const u = c01(t / d), a = Math.sin(Math.PI * u); return { hip: [p[0], p[1] + h * a, p[2]], aim: { uparmL: mv([0.22, -0.96, 0.08], [0.7, 0.7, 0.1], a), loarmL: mv([0.08, -0.95, 0.3], [0.4, 0.9, 0.1], a), uparmR: mv([-0.22, -0.96, 0.08], [-0.7, 0.7, 0.1], a), loarmR: mv([-0.08, -0.95, 0.3], [-0.4, 0.9, 0.1], a) } }; },
  /** runs from p to `to`, facing where he goes */
  run: (to: V, secs: number): Act => (t, p) => { const u = c01(t / secs), w = t * 15, s = Math.sin(w), q = mv(p, to, u); return { hip: [q[0], q[1] + 0.05 * Math.abs(Math.cos(w)) - 0.04, q[2]], turn: [0, Math.atan2(to[0] - p[0], to[2] - p[2]), 0], rot: { spine: [0.2, 0, 0], chest: [0.05, 0.15 * s, 0] }, aim: { uparmL: [0.2, -0.8, -0.7 * s], loarmL: [-0.1, 0.1, 1], uparmR: [-0.2, -0.8, 0.7 * s], loarmR: [0.1, 0.1, 1], uplegL: [0.08, -0.9, 0.75 * s], lolegL: [0, -0.9, Math.min(0, 0.75 * s - 0.5)], uplegR: [-0.08, -0.9, -0.75 * s], lolegR: [0, -0.9, Math.min(0, -0.75 * s - 0.5)] } }; },
  /** thrown through the air onto his back: real arc, `flips` backflips, flailing limbs, a bounce */
  launch: (to: V, secs = 0.85, peak = 1.35, flips = 0): Act => (t, p) => { const u = c01(t / secs), k = c01(t / 0.12), w = t * 19, b = t > secs ? 0.16 * Math.abs(Math.sin((t - secs) * 11)) * Math.exp(-(t - secs) * 7) : 0, q = mv(p, to, u), L = 4 * (peak - (p[1] + to[1]) / 2), s = Math.sin(w) * (1 - 0.8 * sm((u - 0.8) / 0.2)), c = Math.cos(w * 0.9) * (1 - 0.8 * sm((u - 0.8) / 0.2));
    return { face: "flat", hip: [q[0], q[1] + L * u * (1 - u) + b, q[2]], turn: [-(Math.PI / 2 + flips * 2 * Math.PI) * (0.65 * u + 0.35 * sm(u)), 0, 0], rot: { head: [-0.1, 0, 0.25 * s], chest: [-0.15 * k, 0, 0.12 * c] }, aim: { uparmL: [0.95, 0.3 + 0.5 * s, 0.25 * c], loarmL: [0.8, 0.5 + 0.5 * c, 0.3 * s], uparmR: [-0.95, 0.3 - 0.5 * s, 0.25 * c], loarmR: [-0.8, 0.5 - 0.5 * c, 0.3 * s], uplegL: [0.4, -0.85, 0.45 * c + 0.2], lolegL: [0.2, -0.9, -0.3], uplegR: [-0.4, -0.85, -0.45 * c + 0.2], lolegR: [-0.2, -0.9, -0.3] } }; },
  /** flat on his back (head away from +z); lift 0..1 = raises his head and shoulders to look past his feet */
  lie: (lift: (t: number) => number = () => 0, face: Face = "flat"): Act => (t, p) => { const k = lift(t); return { face, hip: [p[0], 0.13, p[2]], turn: [-Math.PI / 2, 0, 0], rot: { spine: [0.18 * k, 0, 0], chest: [0.28 * k + 0.015 * Math.sin(t * 3), 0, 0], neck: [0.4 * k, 0, 0], head: [0.42 * k, 0, 0.12 * (1 - k)] }, aim: { uparmL: mv([0.98, 0.15, -0.05], [0.75, -0.45, -0.4], k), loarmL: mv([0.9, 0.4, -0.05], [0.25, -0.6, 0.1], k), uparmR: mv([-0.95, 0.3, -0.05], [-0.75, -0.45, -0.4], k), loarmR: mv([-0.6, 0.8, -0.05], [-0.25, -0.6, 0.1], k), uplegL: [0.32, -0.94, 0.05], lolegL: [0.2, -0.97, -0.03], uplegR: [-0.4, -0.85, 0.35], lolegR: [-0.2, -0.85, -0.5] } }; },
};
/** cue: at = frame it starts, blend = frames to ease in from the previous pose; hip/turn stay where the last cue left him unless given */
export type Cue = { at: number; act: Act; hip?: V; turn?: V; face?: Face; blend?: number };
export const perform = (cues: Cue[], f: number, fps = 30): Pose => {
  const state = (i: number, g: number): Pose => { const c = cues[i], prev = i && !c.hip ? state(i - 1, c.at) : null, p: V = c.hip ?? prev?.hip ?? [0, 0.95, 0], q = c.act((g - c.at) / fps, p); return { hip: q.hip ?? p, turn: q.turn ?? c.turn ?? (i ? (prev ?? state(i - 1, c.at)).turn : [0, 0, 0]), face: c.face ?? q.face ?? "flat", rot: { ...STAND.rot, ...q.rot }, aim: { ...STAND.aim, ...q.aim } }; };
  let i = 0; while (i < cues.length - 1 && f >= cues[i + 1].at) i++;
  const b = state(i, f), n = cues[i].blend ?? 5, k = i ? sm((f - cues[i].at + 1) / (n + 1)) : 1; if (k >= 1) return b;
  const a = state(i - 1, f), all = (x: Record<string, V>, y: Record<string, V>, d: V) => Object.fromEntries([...new Set([...Object.keys(x), ...Object.keys(y)])].map((m) => [m, mv(x[m] ?? d, y[m] ?? d, k)])), near = (x: number, y: number) => x + Math.round((y - x) / (2 * Math.PI)) * 2 * Math.PI;
  return { hip: mv(a.hip, b.hip, k), turn: mv([near(a.turn[0], a.turn[0]) - Math.round((a.turn[0] - b.turn[0]) / (2 * Math.PI)) * 2 * Math.PI, a.turn[1], a.turn[2]], b.turn, k), face: b.face, rot: all(a.rot, b.rot, [0, 0, 0]), aim: all(a.aim, b.aim, [0, -1, 0]) };
};
export const applyPose = (c: Character, p: Pose) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(...p.turn, "YXZ")); c.group.quaternion.copy(q); c.group.position.set(...p.hip).sub(new THREE.Vector3(0, 0.95, 0).applyQuaternion(q)); c.rig.pose(p.rot, p.aim, p.quat, p.grip); c.setFace(p.face); c.group.updateMatrixWorld(true); };

// ---------------- objects ----------------
export const O = {
  /** thrown from a to b with a peak height, then bounces on the floor height */
  toss: (t: number, a: V, b: V, secs: number, peak: number, floor = b[1]): V => { const u = c01(t / secs), q = mv(a, b, u), L = 4 * (peak - (a[1] + b[1]) / 2), e = t - secs; return [q[0], Math.max(floor, q[1] + L * u * (1 - u)) + (e > 0 ? 0.18 * peak * Math.abs(Math.sin(e * 9)) * Math.exp(-e * 5) : 0), q[2]]; },
  /** scale while landing: squashes, then wobbles back */
  squash: (t: number, k = 0.5): V => { const s = t < 0 ? 0 : k * Math.exp(-t * 7) * Math.cos(t * 26); return [1 + 0.6 * s, 1 - s, 1 + 0.6 * s]; },
  popIn: (t: number) => (t <= 0 ? 0 : 1 - Math.exp(-9 * t) * Math.cos(16 * t)),
  /** builds from still to frantic: use before something breaks */
  rattle: (t: number, secs: number, amp = 0.03): V => { const k = c01(t / secs) ** 2 * amp; return [k * Math.sin(t * 71), k * 0.6 * Math.abs(Math.sin(t * 57)), k * Math.sin(t * 63)]; },
};
