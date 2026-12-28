// His face from close by, for the face style: 0 turned to the left of the picture, 1 to the right, 2 front, 3 side, 4 a little from below, 5 whole body far away
import React from "react";
import * as THREE from "three";
import { Character, smooth, mood, ps1, Basic, Face } from "./kit";
import { SceneLike, Stage } from "./Stage";
type V = [number, number, number];
const VIEW: { yaw: number; nod: number; cam: V; at: V; fov: number; face?: Face }[] = [
  { yaw: -0.5, nod: 0.02, cam: [0, 1.56, 1.25], at: [0, 1.515, 0], fov: 24 }, { yaw: 0.42, nod: 0.02, cam: [0, 1.56, 1.25], at: [0, 1.515, 0], fov: 24 }, { yaw: 0, nod: 0, cam: [0, 1.54, 1.25], at: [0, 1.515, 0], fov: 24 }, { yaw: 1.35, nod: 0, cam: [0, 1.54, 1.25], at: [0, 1.515, 0], fov: 24 }, { yaw: -0.3, nod: -0.1, cam: [0, 1.38, 1.25], at: [0, 1.515, 0], fov: 24 }, { yaw: 0.15, nod: 0, cam: [0, 1.5, 3.4], at: [0, 0.95, 0], fov: 34 } ];
const HANG: Record<string, V> = { uparmL: [0.28, -0.95, 0.02], loarmL: [0.05, -0.97, 0.22], uparmR: [-0.28, -0.95, 0.02], loarmR: [-0.05, -0.97, 0.22] };
class T implements SceneLike { root = new THREE.Group(); m: Character;
  constructor(man: THREE.Object3D, tx: Record<string, THREE.Texture>) { this.m = new Character(man, tx); this.root.add(this.m.group); const L = (o: THREE.Object3D) => this.root.add(o);
    L(new THREE.HemisphereLight("#e8edf0", "#8d8579", 2.0)); const s = new THREE.DirectionalLight("#fff3e2", 1.7); s.position.set(-1.6, 3.4, 2.6); s.castShadow = true; Object.assign(s.shadow.camera, { left: -2, right: 2, top: 2.6, bottom: -1, near: 0.5, far: 9 }); s.shadow.mapSize.set(2048, 2048); s.shadow.bias = -0.0008; s.shadow.normalBias = 0.02; L(s); L(s.target);
    const wall = new THREE.Mesh(new THREE.PlaneGeometry(8, 6), ps1({ color: "#a7a398" })); wall.position.set(0, 2, -1.7); L(wall); }
  update(f: number, cam: THREE.PerspectiveCamera) { const p = VIEW[f % VIEW.length]; this.m.setFace(p.face ?? "flat"); this.m.rig.pose({ head: [p.nod, p.yaw * 0.6, 0], neck: [0, p.yaw * 0.3, 0] }, HANG, {}, { L: 0.14, R: 0.14 }); this.m.group.rotation.y = p.yaw * 0.1; cam.fov = p.fov; cam.position.set(...p.cam); cam.lookAt(...p.at); cam.near = 0.05; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); } }
export const WajahOrang: React.FC = () => <Stage make={(m, t) => new T(m, t)} textures={[]} captions={[]} />;

/** The way the face is animated of his: it is NOT. One photo, no blink, no change of expression, the mouth never moves. Only the head turns slowly, and the body does something. Here he looks past the lens, turns to it, scratches his beanie and goes on staring. */
const ez = (f: number, a: number, b: number) => { const k = Math.max(0, Math.min(1, (f - a) / (b - a))); return k * k * (3 - 2 * k); }, mix3 = (a: V, b: V, k: number): V => [0, 1, 2].map((i) => a[i] + (b[i] - a[i]) * k) as V;
export class Tatap implements SceneLike { root = new THREE.Group(); m: Character;
  constructor(man: THREE.Object3D, tx: Record<string, THREE.Texture>) { this.m = new Character(man, tx); this.root.add(this.m.group); const L = (o: THREE.Object3D) => this.root.add(o);
    L(new THREE.HemisphereLight("#eef1f2", "#94897a", 2.1)); const s = new THREE.DirectionalLight("#fff1dc", 1.6); s.position.set(-1.8, 3.6, 2.6); s.castShadow = true; Object.assign(s.shadow.camera, { left: -2, right: 2.6, top: 2.8, bottom: -1.4, near: 0.5, far: 9 }); s.shadow.mapSize.set(2048, 2048); s.shadow.bias = -0.0008; s.shadow.normalBias = 0.02; L(s); L(s.target);
    const wall = (y: number, h: number, o: THREE.MeshLambertMaterialParameters, z = 0) => { const w = new THREE.Mesh(new THREE.PlaneGeometry(6, h), ps1(o)); w.position.set(0, y + h / 2, -1.1 + z); w.receiveShadow = true; L(w); };
    wall(1.22, 2.2, { color: "#b3a48f" }); wall(0, 1.2, { map: ((q) => { q.repeat.set(5, 1); return q; })(smooth(tx.r7_dinding.clone())), color: "#d6dcdc" }); wall(1.19, 0.05, { color: "#d9d0bf" }, 0.012); }
  update(f: number, cam: THREE.PerspectiveCamera) { const up = ez(f, 50, 66) - ez(f, 112, 128), sc = up > 0.98 ? Math.sin(((f - 66) / 7) * 2 * Math.PI) : 0, br = Math.sin(f * 0.11), yaw = -0.62 + 0.62 * ez(f, 26, 44), tilt = 0.10 * up;
    this.m.setFace("flat"); this.m.rig.pose({ spine: [0.012 * br, 0, 0.02 * up], chest: [0.01 * br, yaw * 0.08, 0], neck: [0, yaw * 0.32, 0], head: [0.03 + 0.012 * sc, yaw * 0.62, tilt] }, { uparmL: [0.26, -0.96, 0.02], loarmL: [0.04, -0.97, 0.22], uparmR: mix3([-0.26, -0.96, 0.02], [-0.66, 0.26, 0.34], up), loarmR: mix3([-0.04, -0.97, 0.22], [0.70, 0.76 + 0.08 * sc, -0.20 + 0.05 * sc], up), }, {}, { L: 0.16, R: 0.16 + 0.10 * up + 0.10 * sc });
    const k = f / 150; cam.fov = 20; cam.position.set(0.02, 1.53, 1.95 - 0.24 * k); cam.lookAt(-0.012, 1.522 + 0.004 * k, 0); cam.near = 0.05; cam.far = 20; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); } }
export const OrangTatap: React.FC = () => <Stage make={(m, t) => new Tatap(m, t)} textures={["r7_dinding"]} captions={[]} />;

/** Every expression once, in the scene, with a number to talk about. The body says it too (shock and anger are small in the face). [first frame, face, caption] */
export const URUT: [number, Basic, string][] = [[0, "flat", "1 datar"], [30, "flat", "2 kedip"], [58, "side", "3 lirik kiri"], [88, "side2", "4 lirik kanan"], [118, "bored", "5 bosan"], [152, "sulk", "6 cemberut"], [188, "shock", "7 kaget"], [222, "angry", "8 marah"], [258, "grin", "9 ceria"], [306, "gape", "10 mulut terbuka"], [354, "flat", "1 datar"]];
export const URUT_END = 378;
export class Urutan implements SceneLike { root: THREE.Group; m: Character; t: Tatap;
  constructor(man: THREE.Object3D, tx: Record<string, THREE.Texture>) { this.t = new Tatap(man, tx); this.root = this.t.root; this.m = this.t.m; }
  update(f: number, cam: THREE.PerspectiveCamera) { const on = (a: number, b: number, u = 6) => ez(f, a, a + u) - ez(f, b - 5, b + 3), br = Math.sin(f * 0.11), l = on(58, 88), r = on(88, 118), bo = on(118, 152, 12), su = on(152, 188, 8), sh = on(188, 222, 4), an = on(222, 258, 7), gr = on(258, 306, 6), ga = on(306, 354, 4), tr = an * Math.sin(f * 2.4) * 0.006;
    this.m.setFace(mood(f, URUT.map(([a, n]) => [a, n] as [number, Basic]), [40]));
    this.m.rig.pose({ spine: [0.012 * br + 0.05 * bo - 0.09 * (sh + ga) + 0.05 * an - 0.02 * gr, 0, 0], chest: [0.01 * br + 0.04 * bo - 0.03 * (sh + ga) + 0.03 * an, 0, 0], neck: [0.03 * bo - 0.05 * (sh + ga), 0.05 * l - 0.05 * r - 0.12 * su, 0], head: [0.02 + 0.03 * bo + 0.10 * su - 0.03 * (sh + ga) + 0.06 * an - 0.04 * gr + 0.012 * gr * Math.sin(f * 0.9) + tr, 0.12 * l - 0.12 * r - 0.16 * su, 0.11 * bo - 0.07 * gr + tr], clavL: [0, 0, 0.12 * (sh + an + ga + 0.5 * gr) - 0.06 * bo], clavR: [0, 0, -0.12 * (sh + an + ga + 0.5 * gr) + 0.06 * bo] },
      { uparmL: mix3([0.26, -0.96, 0.02], [0.42, -0.90, -0.06], sh), loarmL: mix3([0.04, -0.97, 0.22], [0.12, -0.90, 0.42], sh), uparmR: mix3([-0.26, -0.96, 0.02], [-0.42, -0.90, -0.06], sh), loarmR: mix3([-0.04, -0.97, 0.22], [-0.12, -0.90, 0.42], sh) }, {}, { L: 0.16 + 0.8 * an - 0.1 * sh, R: 0.16 + 0.8 * an - 0.1 * sh });
    const k = f / URUT_END; cam.fov = 22; cam.position.set(0.02, 1.52, 1.95 - 0.24 * k); cam.lookAt(-0.008, 1.478, 0); cam.near = 0.05; cam.far = 20; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); } }
export const EkspresiOrang: React.FC = () => <Stage make={(m, t) => new Urutan(m, t)} textures={["r7_dinding"]} captions={URUT.map(([a, , w], i) => [a, URUT[i + 1]?.[0] ?? URUT_END, w])} />;
