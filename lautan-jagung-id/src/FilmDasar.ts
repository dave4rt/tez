// Tools of the whole film "Tombol Hijau": ladder climbing, round holes in the steel, the light, the yard with truck and pipe
import * as THREE from "three"; import type { Character } from "./kit"; import { strut } from "./strut";
import { add, bump, c01, Cam, genggam, L_, Man, mix, Muka, orang, PI, ramp, rnd, sm, Tx, V, v3 } from "./Umum";
import { Alir, AT, Corong, HH, Kerak, PANEL, Pipa, remah, RR, RUNG, S0, TANGGA, tinggi, Truk } from "./Menara"; import { jalan, Satu } from "./Kait";
export const TNH = -0.19, NT_: V = [Math.sin(TANGGA), 0, Math.cos(TANGGA)], XT_: V = [Math.cos(TANGGA), 0, -Math.sin(TANGGA)];
/** the ladder inside for the body, the cap at the iron wall, the corner post of the pipe, mouth of the pipe */
export const TLX = -0.2, TLZ = 0.3, TOPI0: V = [1.9, S0 + 0.05, 0.3], MULUT: V = [-4.6, 2.2, 2.9], TRUKX = -3.75;
export const lerpV = (a: V, b: V, k: number): V => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
/** a point on the outside ladder: along the rung, height, distance from the ladder outward */
export const diTangga = (x: number, y: number, r: number): V => [NT_[0] * (RR + 0.2 + r) + XT_[0] * x, y, NT_[2] * (RR + 0.2 + r) + XT_[2] * x];
type Tg = { at: (x: number, y: number, r: number) => V; bar: V; ke: V; yaw: number; r0: number };
export const TLUAR: Tg = { at: diTangga, bar: XT_, ke: [-NT_[0], 0, -NT_[2]], yaw: TANGGA + PI, r0: 0 };
/** inside: he hangs on the far side and looks to +z */
export const TDALAM: Tg = { at: (x, y, r) => [TLX - x, y, TLZ - r], bar: [-1, 0, 0], ke: [0, 0, 1], yaw: 0, r0: RUNG };
/** he climbs: h = height of his hips. Hands and feet take the rungs in turn (two rungs each) */
export const panjat = (c: Character, f: number, T: Tg, h: number, F: Muka, o: Partial<Man> = {}) => {
  const tk = (rel: number, off: number) => { const p = (h + rel - T.r0) / 0.6 - off, k = Math.floor(p), u = p - k, t = sm(c01(u / 0.5)); return { y: T.r0 + 0.6 * (k + t + off), lift: Math.sin(PI * c01(u / 0.5)) }; };
  const fL = tk(-1.0, 0), fR = tk(-1.0, 0.5), hL = tk(0.42, 0.5), hR = tk(0.42, 0), s = Math.sin((h / 0.6) * 2 * PI);
  // seen from behind his left is at -x of the ladder
  orang(c, f, { hip: T.at(0.02 * s, h, 0.29), yaw: T.yaw, lean: 0.1, side: 0.05 * s, head: [-0.2, 0, 0], fL: T.at(-0.13, fL.y + 0.075, 0.09 + 0.1 * fL.lift), fR: T.at(0.13, fR.y + 0.075, 0.09 + 0.1 * fR.lift), kL: [-T.bar[0] * 0.5 + T.ke[0], 0.3, -T.bar[2] * 0.5 + T.ke[2]], kR: [T.bar[0] * 0.5 + T.ke[0], 0.3, T.bar[2] * 0.5 + T.ke[2]],
    ...genggam("L", T.at(-0.14, hL.y, 0.02 + 0.07 * hL.lift), T.bar, T.ke, [-T.bar[0], -0.6, -T.bar[2]], 1 - 0.6 * hL.lift), ...genggam("R", T.at(0.14, hR.y, 0.02 + 0.07 * hR.lift), T.bar, T.ke, [T.bar[0], -0.6, T.bar[2]], 1 - 0.6 * hR.lift), ...o } as Man, F, []); };
/** a real run or a quick step, no runway */
export const lari = (at: number, path: V[], beat = 6, step = 0.75) => strut({ at, path, beat, step, sway: 0, end: "stand" });
export abstract class FilmDasar extends Satu { truk: Truk; pipa: Pipa; ker: Kerak; ker2: Kerak; lub: { value: THREE.Vector3 }[] = [{ value: new THREE.Vector3(0, 0, 0) }, { value: new THREE.Vector3(0, 0, 0) }]; lampA: THREE.Mesh; mesinL = new THREE.PointLight("#ffe2b8", 0, 5, 1.2); gel = { value: -1 }; gelP = { value: new THREE.Vector3() }; tali: THREE.Mesh; dalamL = new THREE.PointLight("#cfe0ff", 0, 5, 1.0);
  constructor(m: THREE.Object3D, x: THREE.Object3D[], tx: Tx) { super(m, x, tx); const R = this.root, M = this.M;
    this.truk = new Truk(R); this.pipa = new Pipa(R, MULUT); this.kain0();
    this.ker = new Kerak(R, M.mKerak, [[-0.95, 0.35, 0.46], [0.75, 0.75, 0.45], [1.15, -0.8, 0.5], [-0.3, -1.25, 0.55]]);
    this.ker2 = new Kerak(R, M.mKerak, [[-0.75, 1.05, 0.34], [1.0, 0.95, 0.36], [1.25, -0.5, 0.45], [-1.1, -0.6, 0.45]]);
    // red lamp on top of the box: on as long as it is locked
    this.lampA = add(new THREE.SphereGeometry(0.035, 12, 8), new THREE.MeshBasicMaterial({ color: "#ff3a2a" }), [0.17, 0.33, 0.06], M.kotak, false);
    this.mesinL.position.set(0.7, 0.75, 1.7); R.add(this.mesinL, this.dalamL); this.tali = add(new THREE.CylinderGeometry(0.012, 0.012, 1, 6), L_({ color: "#efe6d2" }), [0, 0, 0], R);
    // the lid of the roof hole hinges on the left and stays open
    const T = M.tutupAtap; T.position.set(-0.46, AT + 0.04, 0); T.rotation.order = "YXZ"; T.rotation.y = PI / 2;
    // round holes in the front wall, only for the viewer
    M.depan.traverse((o) => { const mt = (o as THREE.Mesh).material as THREE.MeshLambertMaterial | undefined; if (!mt) return; mt.onBeforeCompile = (s) => { s.uniforms.lubA = this.lub[0]; s.uniforms.lubB = this.lub[1]; s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vWp;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvWp = (modelMatrix * vec4(position, 1.0)).xyz;"); s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vWp; uniform vec3 lubA; uniform vec3 lubB;").replace("void main() {", "void main() {\nif (vWp.z > 0.0 && (distance(vWp.xy, lubA.xy) < lubA.z || distance(vWp.xy, lubB.xy) < lubB.z)) discard;"); }; mt.customProgramCacheKey = () => "lubang"; mt.needsUpdate = true; }); }
  private kainY: number[] = []; private kain0() { const P = this.pipa.kain.geometry.attributes.position as THREE.BufferAttribute; for (let i = 0; i < P.count; i++) this.kainY.push(P.getY(i)); }
  /** sleeve of the pipe: turun 0 rolled up .. 1 hangs down; isi 0..1 = something runs through; tutup = its mouth is tied */
  selang(f: number, turun: number, isi = 0, tutup = 0) { const P = this.pipa.kain.geometry.attributes.position as THREE.BufferAttribute; for (let i = 0; i < P.count; i++) { const y0 = this.kainY[i], u = (y0 + 0.75) / 1.5, a = Math.atan2(P.getX(i), P.getZ(i)), rol = 1 - turun, r = (mix(0.26, 0.2, u) * (1 + isi * 0.16 * Math.sin(y0 * 9 + f * 1.1) + 0.05 * Math.sin(a * 5)) + 0.05 * rol * (0.5 + 0.5 * Math.sin(u * 40))) * mix(1, mix(0.25, 1, sm(u * 1.6)), tutup); P.setXYZ(i, Math.sin(a) * r, 0.75 - (1 - u) * 1.5 * mix(0.24, 1, turun), Math.cos(a) * r); } P.needsUpdate = true; this.pipa.kain.geometry.computeVertexNormals(); this.pipa.g.position.x = 0.012 * isi * Math.sin(f * 2.3); this.pipa.g.position.y = 0.008 * isi * Math.sin(f * 3.1); }
  /** hole i in the steel: middle and radius, k 0 shut .. 1 open */
  lubang(i: 0 | 1, x: number, y: number, r: number, k: number) { this.lub[i].value.set(x, y, r * sm(k)); }
  /** everything back to its place; called first in every scene of the body */
  awal() { this.bersih(); this.lub.forEach((q) => (q.value.z = 0)); this.M.tutupAtap.rotation.x = -2.0; this.M.papan.visible = true; this.tl.g.visible = false; this.tl.g.position.set(TLX, AT, TLZ); this.tl.g.rotation.set(0, 0, 0); this.gumpal.m.visible = this.lantai.m.visible = this.rontok.m.visible = false; for (const k of [this.klp, this.ker, this.ker2]) k.p.flat().forEach((q) => (q.visible = false)); this.M.putar(0); this.M.warna(0); this.M.lapisan({ d: 0, r: 1.6 }); this.truk.g.visible = false; this.pipa.g.visible = true; this.selang(0, 0); this.tali.visible = false; this.mesinL.intensity = 0; this.dalamL.intensity = 0; this.sep.g.rotation.set(0, 0, 0); this.kepala(1); this.topi.g.traverse((o) => { o.castShadow = true; }); this.b.group.traverse((o) => { if ((o as THREE.Mesh).isMesh) o.castShadow = true; }); this.sun.target.position.set(0, 1.6, 1.5); this.sun.position.set(6, 9, 9); this.atas.target.position.set(0.1, S0, 0.4); this.atas.position.set(0.1, AT - 0.2, 0.3); this.sor.position.set(0, AT - 2.15, 0); this.sor.rotation.set(0, 0, 0); this.sor.visible = false; this.H.g.visible = true; }
  /** k 0 = morning / noon, 1 = late afternoon; merah = the last orange light */
  luar(k: number, merah = 0) { const W = (a: string, b: string, c: string) => new THREE.Color(a).lerp(new THREE.Color(b), k).lerp(new THREE.Color(c), merah); this.H.g.visible = true; this.H.sore(0.75 * k); if (merah) { this.H.mLangit.uniforms.a.value.lerp(new THREE.Color("#5f7fb8"), merah); this.H.mLangit.uniforms.b.value.lerp(new THREE.Color("#ff9d4d"), merah); } this.hemi.color.copy(W("#ffffff", "#fff0da", "#ffd9b8")); this.hemi.groundColor.copy(W("#8d8a80", "#a39a88", "#8c7a6c")); this.hemi.intensity = mix(mix(1.8, 1.35, k), 1.2, merah); this.sun.visible = true; this.sun.color.copy(W("#fff0da", "#ffdcae", "#ff9a52")); this.sun.intensity = mix(2.4, 2.7, k); this.sun.position.set(mix(4, 7.5, k), mix(11, 6.5, k), mix(8, 8, k)); this.tepi.intensity = 0.7; this.atas.intensity = 0; }
  /** in the tower: cold light from the hole. The front wall is open above the crust */
  dalam(belah = false) { this.campur(1); this.H.g.visible = false; this.tl.g.visible = true; this.M.tampil({ depan: false, bawah: !belah, atap: true, mesin: belah }); this.M.papan.visible = this.M.tangga.visible = false; this.truk.g.visible = this.pipa.g.visible = false; this.tepi.intensity = 1.3; this.sor.visible = true; this.dalamL.intensity = 1.6; this.dalamL.position.set(0.2, S0 + 1.6, 2.6); }
  sepeda(x: number, z: number, rot = PI, miring = 0, gulir = 0) { this.sep.g.visible = true; this.sep.g.position.set(x, TNH, z); this.sep.g.rotation.set(miring * Math.cos(rot), rot, 0); this.sep.gulir(gulir); }
  /** the bicycle leans at the post of the pipe */
  sepedaTiang() { this.sepeda(-3.2, 1.86, PI, -0.16); }
  /** padlock anywhere, in metres of the box */
  gembokDi(p: V, rz = 0) { this.M.gembok.position.set(...p); this.M.gembok.rotation.set(0, 0, rz); }
  lampu(on: boolean) { (this.lampA.material as THREE.MeshBasicMaterial).color.set(on ? "#ff3a2a" : "#4a211d"); }
  crumbs(cam: Cam, fn: (i: number) => [number, number, number, number]) { this.asap2(cam, fn); } }
/** world position of the lower edge of the lid */
export const bibir = (buka: number): V => { const a = buka * 3.0; return [PANEL[0], PANEL[1] + 0.31 - 0.64 * Math.cos(a), PANEL[2] + 0.17 + 0.64 * Math.sin(a)]; };
export const GD: V = [0, -0.335, 0.215], GS: V = [0.285, -0.1, 0.1];
export const dunia = (p: V): V => [PANEL[0] + p[0], PANEL[1] + p[1], PANEL[2] + p[2]];
void [Alir, bump, HH, jalan, remah, rnd, tinggi, ramp, v3]; export type { Corong };
