// Camera moves by name + a small "director" that picks them from what each line of the narration does.
import * as THREE from "three";
import { track } from "./track";
export type V = [number, number, number];
/** at = point to film (a function when it moves). yaw 0 = in front of him, + = from screen right; pitch + = from above (degrees). dist in metres. */
export type Move = "still" | "pushIn" | "pullOut" | "crashIn" | "crashOut" | "whip" | "orbit" | "track" | "topDown" | "low" | "rise" | "dolly" | "punch" | "path";
/** one continuous camera through the whole film: [frame, atX, atY, atZ, dist, yaw, pitch, fov?, roll?]. Zooms, orbits and flights are just keys; 4-6 frames apart = extreme, 40 apart = slow */
export type CamKey = number[];
export type Shot = { from: number; to: number; move: Move; at: V | ((f: number) => V); dist: number; yaw?: number; pitch?: number; fov?: number; roll?: number;
  /** frame (absolute) where a crash / whip / punch lands */ hit?: number; /** whip and crash: where the lens was looking before */ start?: V | ((f: number) => V); /** small breathing sway, 1 = nervous */ hand?: number; /** crash: how close it gets, as a share of dist */ zoom?: number; /** small zoom pulse on an impact */ kicks?: [frame: number, amount: number][]; /** what the check must find in frame */ needs?: "face" | "body" | "none"; shakes?: [frame: number, amount: number][]; /** move "path": the keys, shared by all shots of one take; loop = film length when the end must flow into frame 0 */ keys?: CamKey[]; loop?: number; /** continues the shot before without a cut (path), or flies over from it in this many frames (other moves) */ link?: boolean | number ; /** why this cut is needed: new place, inside of something, far angle */ cut?: string };
const c01 = (x: number) => Math.max(0, Math.min(1, x)), sm = (x: number) => { x = c01(x); return x * x * (3 - 2 * x); }, mix = (a: number, b: number, k: number) => a + (b - a) * k, rad = Math.PI / 180;
/** fast hit with a small overshoot that settles */
const snap = (x: number) => (x <= 0 ? 0 : 1 - Math.exp(-1.15 * x) * Math.cos(0.95 * x));
const pt = (p: V | ((f: number) => V), f: number) => new THREE.Vector3(...(typeof p === "function" ? p(f) : p));
/** keeps the lens inside the set: [min, max] corners */
export const ROOM = { min: [-2.1, 0.12, -0.95] as V, max: [2.1, 2.6, 3.6] as V };
/** every shot gets a slow zoom of at least 10 % on top of its move (user's rule); check.py measures it */
export const film = (s: Shot, f: number, cam: THREE.PerspectiveCamera, room = ROOM, before?: Shot) => {
  const u = c01((f - s.from) / Math.max(1, s.to - s.from)), hit = s.hit ?? s.from + 6, h = snap((f - hit) * (s.move.startsWith("crash") ? 0.65 : 1)), at = pt(s.at, f);
  let yaw = s.yaw ?? 0, pitch = s.pitch ?? 5, d = s.dist, fov = s.fov ?? 52, roll = s.roll ?? 0;
  switch (s.move) {
    case "pushIn": d *= mix(1.3, 0.85, sm(u)); break;
    case "pullOut": d *= mix(0.7, 1.35, sm(u)); break;
    case "crashIn": d *= f < hit ? mix(1.12, 1, c01((f - s.from) / Math.max(1, hit - s.from))) : mix(1, s.zoom ?? 0.36, h) * (1 - 0.11 * c01((f - hit) / Math.max(1, s.to - hit))); if (s.start) at.lerpVectors(pt(s.start, f), at, h); roll += 2.5 * h; break;
    case "crashOut": if (s.start) at.lerpVectors(pt(s.start, f), at, h); d *= mix(s.zoom ?? 0.3, 1, h) * (f < hit ? 1 - 0.008 * (f - s.from) : 1 - 0.0018 * (f - hit)); break;
    case "whip": at.lerpVectors(pt(s.start ?? s.at, f), at, h); d *= 1 - 0.13 * sm(u); roll += 9 * Math.sin(Math.PI * c01((f - hit) / 6)); break;
    case "orbit": yaw += mix(-32, 32, sm(u)); d *= mix(1.07, 0.94, u); break;
    case "track": at.copy(pt(s.at, f - 2)); yaw += mix(-3, 3, u); d *= mix(1.07, 0.94, u); break;
    case "path": { const k = track(s.keys!.map((q) => [q[0], q[1], q[2], q[3], Math.log(q[4]), q[5], q[6], q[7] ?? 48, q[8] ?? 0]), f, s.loop); at.set(k[0], k[1], k[2]); d = Math.exp(k[3]); yaw = k[4]; pitch = k[5]; fov = k[6]; roll = k[7]; break; }
    case "topDown": pitch = 80; roll += mix(-8, 10, u); d *= mix(1.25, 0.9, sm(u)); break;
    case "low": pitch = -16; d *= mix(1.15, 0.92, sm(u)); break;
    case "rise": pitch += mix(-10, 28, sm(u)); d *= mix(0.9, 1.25, sm(u)); break;
    case "dolly": { const k = sm(u); fov = mix(28, 78, k); d *= Math.tan(26 * rad) / Math.tan((fov / 2) * rad); break; } // background stretches, face keeps its size
    case "punch": { const n = Math.floor(c01((f - s.from) / Math.max(1, hit - s.from)) * 3); d *= [1, 0.68, 0.45, 0.32][Math.min(3, n)]; break; } // three jump cuts closer
    default: { const w = s.from % 2 ? -1 : 1; yaw += w * mix(-4, 4, u); pitch += mix(1, -1, u); d *= mix(1.06, 0.93, u); } // "still" is never frozen: a slow, even drift
  }
  for (const [k, g] of s.kicks ?? []) if (f >= k) d *= 1 - g * Math.exp(-(f - k) / 5);
  if (before && typeof s.link === "number" && f < s.from + s.link) { const g = new THREE.PerspectiveCamera(); film(before, Math.min(f, before.to + 8), g, room); const q = g.userData, k = sm((f - s.from + 1) / (s.link + 1)); at.lerpVectors(q.at, at, k); d = Math.exp(mix(Math.log(q.dist), Math.log(d), k)); yaw = mix(q.yaw, yaw, k); pitch = mix(q.pitch, pitch, k); fov = mix(q.fov, fov, k); roll = mix(q.roll, roll, k); } // flies over instead of cutting
  Object.assign(cam.userData, { at: at.clone(), dist: d, yaw, pitch, fov, roll });
  const a = yaw * rad, b = pitch * rad, p = new THREE.Vector3(Math.sin(a) * Math.cos(b), Math.sin(b), Math.cos(a) * Math.cos(b)).multiplyScalar(Math.max(0.16, d)).add(at), n = 0.012 * (s.hand ?? 0.25);
  p.x += n * (Math.sin(f * 0.31) + 0.5 * Math.sin(f * 0.83)); p.y += n * (Math.sin(f * 0.37 + 2) + 0.5 * Math.sin(f * 0.71));
  for (const [k, g] of s.shakes ?? []) if (f >= k) { const e = g * Math.exp(-(f - k) / 6); p.x += e * Math.sin(f * 2.7); p.y += e * Math.cos(f * 3.3); roll += 40 * e * Math.sin(f * 2.1); }
  p.clamp(new THREE.Vector3(...room.min), new THREE.Vector3(...room.max));
  cam.position.copy(p); cam.up.set(0, 1, 0); if (s.move === "topDown") cam.up.set(0, 0, -1); cam.lookAt(at); cam.rotateZ(roll * rad); cam.fov = fov; cam.near = 0.03; cam.far = 20; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
};
export const shotAt = (shots: Shot[], f: number) => shots.find((s) => f >= s.from && f < s.to) ?? shots[shots.length - 1];

// ---------------- the director ----------------
/** what a line of narration does */
export type Intent = "shock" | "claim" | "explain" | "detail" | "scale" | "turn" | "danger" | "action" | "joke" | "payoff";
/** best move first; the list is the variety to draw from */
const MOVES: Record<Intent, Move[]> = { shock: ["crashIn", "track", "still"], claim: ["pushIn", "still"], explain: ["still", "pushIn", "track"], detail: ["pushIn", "topDown", "still"], scale: ["crashOut", "pullOut", "rise"], turn: ["whip", "still", "punch"], danger: ["pushIn", "low", "dolly"], action: ["track", "still", "low"], joke: ["still", "crashIn", "pushIn"], payoff: ["pushIn", "topDown", "still"] };
export const LOUD: Move[] = ["crashIn", "crashOut", "whip", "punch", "dolly"];
/** pick a move per beat. Loud moves are there to grab the eye, with at least two calm shots between them */
export const direct = (beats: Intent[]): Move[] => { const out: Move[] = [], uses: Partial<Record<Move, number>> = {}; for (const b of beats) { const p = out[out.length - 1], tired = out.slice(-2).some((m) => LOUD.includes(m)); const ok = MOVES[b].filter((m) => (m !== p || m === "still") && !(tired && LOUD.includes(m))), m = [...(ok.length ? ok : (["still", "pushIn", "track"] as Move[]).filter((x) => x !== p))].sort((x, y) => (uses[x] ?? 0) - (uses[y] ?? 0))[0]; out.push(m); uses[m] = (uses[m] ?? 0) + 1; } return out; };
/** the hook ends at the first full stop of the narration (user's rule), as a frame; words = public/words.json. No stop found = 0: look into the script */
export const hookEnd = (words: { w: string; e: number }[], fps = 30) => Math.round((words.find((x) => !/^(dr|mr|mrs|ms|prof|st|vs|no|jl)\.$/i.test(x.w) && /[.!?]["'\u201d\u2019)]*$/.test(x.w))?.e ?? 0) * fps);
/** warnings about a shot list (frames at 30 fps); print them before rendering. hook = hookEnd(words): checks the user's rules for the hook */
export const lint = (shots: Shot[], firstCaption = 0, events: number[] = [], hook = 0): string[] => { const w: string[] = [], loud = (s: Shot) => LOUD.includes(s.move);
  if (!events.some((k) => k <= 30)) w.push("hook: no surprising ACTION in the first second (list action hits in events)");
  const ev = [...events].sort((a, b) => a - b); for (let i = 1; i < ev.length; i++) if (ev[i] - ev[i - 1] < 12) w.push(`actions at ${ev[i - 1]} and ${ev[i]} overlap: one thing at a time, at least 12 frames apart`); if (firstCaption > 10) w.push("hook: first words appear after frame 10"); if (hook) { const H = shots.filter((s) => s.from < hook), n = events.filter((k) => k < hook).length, c = H.filter((s, i) => i && !s.link).length, near = Math.min(...H.flatMap((s) => (s.keys ? s.keys.filter((k) => k[0] < hook).map((k) => k[4]) : [s.dist]))); if (n < 4) w.push(`hook: ${n} actions up to the first full stop (frame ${hook}), at least 4`); if (c > 1) w.push(`hook: ${c} changes of clip, at most 1`); if (!H.some((s) => (s.shakes ?? []).some(([k]) => k < hook))) w.push("hook: no shake on a blow"); if (near > 1.5) w.push(`hook: no close-up (the nearest lens is ${near.toFixed(1)} m away)`); } else w.push("hook: its rules were not checked, pass hookEnd(words) as the fourth argument");
  shots.forEach((s, i) => { const p = shots[i - 1]; if (p && p.to !== s.from) w.push(`shot ${i + 1}: gap or overlap at frame ${s.from}`); if (p && p.move === s.move && s.move !== "still" && s.move !== "path") w.push(`shot ${i + 1}: ${s.move} twice in a row`); if (s.to - s.from > 135 && s.move !== "path" && s.from >= hook) w.push(`shot ${i + 1}: longer than 4.5 s`); if (loud(s)) { const h = s.hit ?? s.from + 6, near = events.find((e) => e > h - 6 && e < h + 7); if (near !== undefined) w.push(`shot ${i + 1}: camera hit at ${h} fights the action at ${near}: move it before (points at the cause) or after (shows the reaction)`); const g = loud(p ?? s) && p ? h - (p.hit ?? p.from + 6) : 99; if (g < 30) w.push(`shot ${i + 1}: two loud moves within a second`); } });
  const A = (s: Shot, end: boolean) => { const k = s.keys?.length ? s.keys[end ? s.keys.length - 1 : 0] : null; return k ? { p: [k[1], k[2], k[3]], y: k[5] } : { p: pt(s.at, end ? s.to - 1 : s.from).toArray(), y: s.yaw ?? 0 }; }; shots.forEach((s, i) => { const p = shots[i - 1]; if (!p || s.link || s.cut || s.from < hook - 9) return; const a = A(p, true), b = A(s, false), d = Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2]); if (d < 1.2 && Math.abs(((a.y - b.y + 540) % 360) - 180) < 90) w.push(`cut at frame ${s.from} to the same thing from nearly the same side: glide there instead, or write in cut: "..." which new place or far angle it is`); }); // user's rule, 28 Dec 2026
  if (shots.filter(loud).length > Math.max(2, Math.ceil(shots.length / 3))) w.push("too many loud camera moves: they stop surprising"); for (let a = 0; a + 75 < shots[shots.length - 1].to; a += 15) if (!events.some((k) => k >= a && k < a + 75) && !shots.some((s) => s.from > a && s.from < a + 75)) { w.push(`nothing happens around frame ${a}`); break; } return w; };
