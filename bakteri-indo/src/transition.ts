// The epic transition at the end of the hook: something this world really makes (steam, smoke, dust, flour, snow, spray) bursts at the lens, the hard cut hides behind it, and the lens flies out of it into the story.
import * as THREE from "three";
const c01 = (x: number) => Math.max(0, Math.min(1, x)), rnd = (i: number, k: number) => { const s = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return s - Math.floor(s); };
type Puff = { x: number; y: number; z: number; r: number; a0: number; a1: number; b0: number; b1: number; dx: number; dy: number };
export class FlyThrough {
  m: THREE.InstancedMesh; private d = new THREE.Object3D(); private p: Puff[] = [];
  /** from = first puff, cut = frame of the hard cut (fully hidden), to = picture free again. tint = [sunny side, body, shadow side, glow from below] */
  constructor(private root: THREE.Object3D, public from: number, public cut: number, public to: number, tint: [string, string, string, string] = ["#f7f3ff", "#c3bbdd", "#7a709f", "#ff9d63"]) {
    const g = new THREE.IcosahedronGeometry(1, 1), n = g.attributes.position.count, col = new Float32Array(n * 3), [A, B, C, D] = tint.map((c) => new THREE.Color(c)), L = new THREE.Vector3(-0.35, 0.8, 0.5).normalize(), v = [0, 1, 2].map(() => new THREE.Vector3());
    for (let i = 0; i < n; i += 3) { v.forEach((q, j) => q.fromBufferAttribute(g.attributes.position as THREE.BufferAttribute, i + j)); const no = v[1].clone().sub(v[0]).cross(v[2].clone().sub(v[0])).normalize(), k = Math.round(c01(no.dot(L) * 0.55 + 0.36) * 5) / 5, c = k > 0.5 ? B.clone().lerp(A, (k - 0.5) * 2) : C.clone().lerp(B, k * 2); if (no.y < -0.55) c.lerp(D, 0.45); for (let j = 0; j < 3; j++) c.toArray(col, (i + j) * 3); }
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    // two closed walls of big puffs: the near one opens while the far one still hides the cut, so that something always moves. Small puffs fly ahead and trail behind
    const X = 5, Y = 8, grid = X * Y; for (let i = 0; i < grid * 2 + 40; i++) { const far = i >= grid && i < grid * 2, wall = i < grid * 2, j = i % grid, x = wall ? (((j % X) + 0.5) / X * 2 - 1) * 0.64 + (rnd(i, 1) - 0.5) * 0.12 : (rnd(i, 1) - 0.5) * 1.3, y = wall ? ((Math.floor(j / X) + 0.5) / Y * 2 - 1) * 1.05 + (rnd(i, 2) - 0.5) * 0.12 : (rnd(i, 2) - 0.5) * 2.2, w = Math.atan2(y, x), late = rnd(i, 5);
      const [a0, a1, b0, b1] = !wall ? [from + 6 * late, cut - 2 + 2 * late, cut + 4 * rnd(i, 8), to] : far ? [from + 2 * late, cut - 1, cut + 1.2 * rnd(i, 8), to - 1] : [from + 2.5 * late, cut - 3, cut - 2.5 + 2 * rnd(i, 8), cut + 5];
      this.p.push({ x, y, z: far ? 0.5 + 0.1 * rnd(i, 3) : wall ? 0.3 + 0.08 * rnd(i, 3) : 0.2 + 0.06 * rnd(i, 3), r: wall ? 0.25 + 0.07 * rnd(i, 4) : 0.04 + 0.09 * rnd(i, 4), a0, a1, b0, b1, dx: Math.cos(w), dy: Math.sin(w) }); }
    this.m = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, toneMapped: false }), this.p.length); this.m.frustumCulled = false; this.m.matrixAutoUpdate = false; this.m.renderOrder = 50; root.add(this.m);
  }
  /** call after the camera of this frame is set */
  update(f: number, cam: THREE.PerspectiveCamera) {
    this.m.visible = f > this.from && f < this.to; if (!this.m.visible) return; cam.updateMatrixWorld(); this.root.updateMatrixWorld();
    this.m.matrix.copy(this.root.matrixWorld).invert().multiply(cam.matrixWorld); this.m.matrixWorldNeedsUpdate = true;
    const h = Math.tan((cam.fov * Math.PI) / 360);
    this.p.forEach((q, i) => { const u = c01((f - q.a0) / (q.a1 - q.a0)), s = 1 - (1 - u) ** 2, e = c01((f - q.b0) / (q.b1 - q.b0)), far = 0.12 + 0.88 * s, out = 2.4 * e ** 1.5, H = h * q.z, grow = u <= 0 ? 0 : s ** 0.55 * (1 + 0.012 * Math.max(0, f - this.from) + 0.35 * e); // arrives as one dense cloud, leaves past the lens: one flight, not a wipe
      this.d.position.set((q.x * far + q.dx * out) * H, (q.y * far + q.dy * out) * H, -q.z); this.d.rotation.set(0, 0, (rnd(i, 6) - 0.5) * 0.9 + (f - this.from) * (rnd(i, 7) - 0.5) * 0.09); this.d.scale.setScalar(Math.max(1e-4, q.r * grow * H)); this.d.updateMatrix(); this.m.setMatrixAt(i, this.d.matrix); });
    this.m.instanceMatrix.needsUpdate = true;
  }
}
