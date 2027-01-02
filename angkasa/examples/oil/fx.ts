// Fire, fireballs, jets: everything in flat facets, all deterministic (driven by the frame number only)
import * as THREE from "three"; import { rnd } from "./kit"; import { osc } from "./track";
export type V = [number, number, number];
export const c01 = (x: number) => Math.max(0, Math.min(1, x)), sm = (x: number) => { x = c01(x); return x * x * (3 - 2 * x); }, mix = (a: number, b: number, k: number) => a + (b - a) * k;
/** particle jet (from the train film): each bit leaves `from` along `dir` and loops while on */
export class Jet {
  m: THREE.InstancedMesh; private d = new THREE.Object3D();
  constructor(par: THREE.Object3D, public n: number, mat: THREE.Material, geo: THREE.BufferGeometry, public o: { from: V; dir: V; spread: number; life: number; g?: number; size: [number, number]; stretch?: number; jitter?: number | V }) { this.m = new THREE.InstancedMesh(geo, mat, n); this.m.frustumCulled = false; par.add(this.m); }
  /** t = s since start (off when negative), k = strength, stop = s after which nothing new leaves */
  update(t: number, k = 1, stop = 1e9) { const { from, dir, spread, life, g = 0, size, stretch = 1 } = this.o, J = this.o.jitter ?? 0, jit = typeof J === "number" ? [J, J, J] : J; this.m.visible = t >= 0 && k > 0.01 && t < stop + life;
    if (!this.m.visible) return; for (let i = 0; i < this.n; i++) { const born = (i / this.n) * life, a = t - born, turn = Math.floor(a / life), u = a < 0 ? -1 : a / life - turn, start = born + turn * life, q = i + turn * 131, v = dir.map((x, j) => (x + (rnd(q, j) - 0.5) * spread) * k), s = u * life;
      const on = u >= 0 && start <= stop; this.d.position.set(from[0] + (rnd(q, 7) - 0.5) * jit[0] + v[0] * s, from[1] + (rnd(q, 8) - 0.5) * jit[1] + v[1] * s - g * s * s, from[2] + (rnd(q, 9) - 0.5) * jit[2] + v[2] * s);
      const z = on ? mix(size[0], size[1], u) * (u > 0.75 ? (1 - u) * 4 : 1) * (0.7 + 0.6 * rnd(q, 5)) : 0; this.d.lookAt(this.d.position.x + v[0], this.d.position.y + v[1] - 2 * g * s, this.d.position.z + v[2]); this.d.scale.set(z, z, z * stretch); this.d.updateMatrix(); this.m.setMatrixAt(i, this.d.matrix); }
    this.m.instanceMatrix.needsUpdate = true; }
}
const tongue = () => { const g = new THREE.BufferGeometry(); // a bent flame of six flat facets, 1 high, base at 0
  const p = [[-0.3, 0], [0.3, 0], [-0.46, 0.28], [0.44, 0.24], [-0.2, 0.62], [0.27, 0.56], [0.08, 1]]; g.setAttribute("position", new THREE.Float32BufferAttribute(p.flatMap(([x, y]) => [x, y, 0]), 3)); g.setIndex([0, 1, 3, 0, 3, 2, 2, 3, 5, 2, 5, 4, 4, 5, 6]); return g; };
const LAYERS: [string, number, number][] = [["#f2400f", 1, 0], ["#ff8d14", 0.72, 0.006], ["#ffd22e", 0.46, 0.012], ["#fff6c4", 0.24, 0.018]];
/** burning patch: tongues that always face the lens, four flat colours each */
export class Fire {
  g = new THREE.Group(); private ms: THREE.InstancedMesh[]; private d = new THREE.Object3D();
  constructor(par: THREE.Object3D, public n: number, /** half size of the burning area, x and z */ public R: [number, number], public h: number, public seed = 0, public loop = 776, /** width of a tongue as a share of its height */ public w = 0.62) { par.add(this.g); this.ms = LAYERS.map(([c]) => { const m = new THREE.InstancedMesh(tongue(), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide }), n); m.frustumCulled = false; this.g.add(m); return m; }); }
  /** k = size 0..; lean = metres the tips are blown to x; back = keep all tongues behind z = 0 (cutaway); cap = highest tip above the base */
  update(f: number, k: number, cam: THREE.Camera, o: { lean?: number; back?: boolean; cap?: number; hole?: number } = {}) { this.g.visible = k > 0.02; if (!this.g.visible) return; const W = (sp: number, ph: number) => osc(f, this.loop, sp, ph);
    this.g.updateWorldMatrix(true, false); const c = cam.position.clone().applyMatrix4(this.g.matrixWorld.clone().invert()), F = new THREE.Vector3();
    for (let i = 0; i < this.n; i++) { const s = i + this.seed * 37, a = rnd(s) * 6.283, r = Math.sqrt(mix(o.hole ?? 0, 1, rnd(s, 1))), x = Math.cos(a) * r * this.R[0]; let z = Math.sin(a) * r * this.R[1]; if (o.back) z = -Math.abs(z) - 0.004;
      const lick = 0.78 + 0.26 * W(9 + 5 * rnd(s, 2), s) + 0.16 * W(21 + 8 * rnd(s, 3), s * 2.3), H = Math.min(o.cap ?? 99, this.h * k * (1.15 - 0.55 * r) * (0.6 + 0.6 * rnd(s, 4)) * lick), wd = this.h * Math.min(1.25, 0.45 + 0.55 * k) * this.w * (0.75 + 0.5 * rnd(s, 5)) * Math.min(1, k * 3), yaw = Math.atan2(c.x - x, c.z - z); F.set(Math.sin(yaw), 0, Math.cos(yaw));
      LAYERS.forEach(([, q, off], j) => { this.d.position.set(x, 0, z).addScaledVector(F, off * Math.max(0.3, this.h * 2)); this.d.rotation.set(0, yaw, 0); this.d.rotateZ(0.16 * W(7 + 4 * rnd(s, 6), s * 1.7) - (o.lean ?? 0)); this.d.scale.set(wd * (0.35 + 0.65 * q) * (rnd(s, 7) > 0.5 ? 1 : -1), H * q * (1 + 0.1 * W(26, s + j)), 1); this.d.updateMatrix(); this.ms[j].setMatrixAt(i, this.d.matrix); }); }
    this.ms.forEach((m) => (m.instanceMatrix.needsUpdate = true)); }
}
const faceted = (g: THREE.BufferGeometry, lo = 0.72) => { const q = g.index ? g.toNonIndexed() : g, n = q.attributes.position.count, c: number[] = [], p = q.attributes.position; for (let i = 0; i < n; i += 3) { const y = (p.getY(i) + p.getY(i + 1) + p.getY(i + 2)) / 3, v = mix(lo, 1, c01(0.5 + 0.5 * y + 0.4 * (rnd(i, 3) - 0.5))); for (let k = 0; k < 3; k++) c.push(v, v, v); } q.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); return q; };
export const puffGeo = () => faceted(new THREE.IcosahedronGeometry(1, 1));
const RAMP: [number, THREE.Color][] = ([[0, "#fffbe0"], [0.16, "#ffe04a"], [0.36, "#ffa01e"], [0.56, "#f2520f"], [0.72, "#9c2a14"], [0.84, "#4d3a3a"], [1.4, "#6b5f60"]] as [number, string][]).map(([t, c]) => [t, new THREE.Color(c)]);
const ramp = (t: number, o: THREE.Color) => { let i = 0; while (i < RAMP.length - 2 && t > RAMP[i + 1][0]) i++; const [a, A] = RAMP[i], [b, B] = RAMP[i + 1]; return o.copy(A).lerp(B, c01((t - a) / (b - a))); };
/** a rolling ball of fire that turns to smoke */
export class Fireball {
  m: THREE.InstancedMesh; private d = new THREE.Object3D(); private c = new THREE.Color();
  constructor(par: THREE.Object3D, public n: number, public seed = 0) { this.m = new THREE.InstancedMesh(puffGeo(), new THREE.MeshBasicMaterial({ vertexColors: true }), n); this.m.frustumCulled = false; par.add(this.m); this.m.setColorAt(0, this.c); }
  /** t = s since the blast, at = where it starts, R = radius when full, life = s until it is gone, up = how far it climbs, col = column under the ball (0..1) */
  update(t: number, at: V, R: number, life: number, up = 0.6, flat = 1) { this.m.visible = t >= 0 && t < life; if (!this.m.visible) return; const u = t / life, grow = 1 - Math.exp(-t * 11);
    for (let i = 0; i < this.n; i++) { const s = i + this.seed * 91, a = rnd(s) * 6.283, y = rnd(s, 1) * 1.5 - 0.5, h = Math.sqrt(Math.max(0, 1 - y * y)), r = R * grow * (0.25 + 0.72 * rnd(s, 2)), stem = i % 4 === 0 ? rnd(s, 6) : 1, sz = R * 0.34 * (0.6 + 0.8 * rnd(s, 3)) * Math.min(1, t * 14) * (1 - sm((u - 0.45 - 0.3 * rnd(s, 4)) / 0.28)) * (stem < 1 ? 0.7 : 1);
      this.d.position.set(at[0] + Math.cos(a) * h * r * (stem < 1 ? 0.45 : 1), at[1] + (up * grow + 0.35 * t + y * r * flat) * stem, at[2] + Math.sin(a) * h * r * (stem < 1 ? 0.45 : 1)); this.d.rotation.set(s + t * 1.6, s * 2 + t, s * 3); this.d.scale.setScalar(Math.max(0, sz)); this.d.updateMatrix(); this.m.setMatrixAt(i, this.d.matrix); this.m.setColorAt(i, ramp(u * 0.8 + 0.22 * rnd(s, 5) - 0.1 + 0.1 * (1 - y), this.c)); }
    this.m.instanceMatrix.needsUpdate = true; this.m.instanceColor!.needsUpdate = true; }
}
/** water: a wobbling blue blob with small ones around it */
export const blobGeo = () => { const g = new THREE.IcosahedronGeometry(1, 2); return g; };
