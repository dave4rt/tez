// Worked example (5 s, 3 shots): push-in -> macro insert -> blast, fall, face close-up. Copy this file for a new scene.
import React from "react";
import * as THREE from "three";
import { Caption, SceneLike, Stage } from "./Stage";
import { canvasTex, Character, crisp, Face, ps1, Rig, rnd } from "./kit";

const BOOM = 104, B = 60; // explosion frame, start of shot B
type V = [number, number, number];
/** expression per frame; his mouth stays shut, the voice-over speaks */
const faceAt = (f: number): Face => { return f < 26 ? "flat" : f < 55 ? "sulk" : f < BOOM ? (f < B ? "sulk" : "side2") : f < 122 ? "shock" : f < 138 ? "flat" : "sulk"; };
const c01 = (x: number) => Math.max(0, Math.min(1, x)), sm = (x: number) => { x = c01(x); return x * x * (3 - 2 * x); }, mix = (a: number, b: number, k: number) => a + (b - a) * k;
const mv = (a: V, b: V, k: number): V => [mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k)];
const MW: V = [0.42, 1.09, -1.28]; // microwave centre

export class Scene implements SceneLike {
  root = new THREE.Group(); actor: Character; rig: Rig; man: THREE.Group; egg: THREE.Mesh; egg2: THREE.Mesh; plate: THREE.Mesh; mw: THREE.Group; door = new THREE.Group(); lamp: THREE.PointLight; boom: THREE.PointLight;
  inside: THREE.MeshBasicMaterial; bits: THREE.InstancedMesh; smoke: THREE.Mesh[] = []; flash: THREE.Mesh; clock: THREE.Mesh;
  constructor(gltf: THREE.Object3D, tx: Record<string, THREE.Texture>) {
    const R = this.root;
    const box = (w: number, h: number, d: number, m: THREE.Material | THREE.Material[], p: V, par: THREE.Object3D = R) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(...p); o.castShadow = o.receiveShadow = true; par.add(o); return o; };
    const T = (n: string, x: number, y: number) => crisp(tx[n].clone(), x, y);
    // floor: worn checker lino
    const chk = canvasTex(128, 128, (g) => { for (let y = 0; y < 2; y++) for (let x = 0; x < 2; x++) { g.fillStyle = (x + y) % 2 ? "#d8cdb2" : "#4d6b62"; g.fillRect(x * 64, y * 64, 64, 64); } for (let i = 0; i < 2600; i++) { g.fillStyle = rnd(i) > 0.5 ? "rgba(255,255,255,.10)" : "rgba(40,25,10,.13)"; g.fillRect(rnd(i, 1) * 128, rnd(i, 2) * 128, 1 + 3 * rnd(i, 3), 1 + 2 * rnd(i, 4)); } });
    chk.repeat.set(6, 6);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(6, 6, 12, 12), ps1({ map: chk })); fl.rotation.x = -Math.PI / 2; fl.position.z = 0.8; fl.receiveShadow = true; R.add(fl);
    const wall = ps1({ map: T("wall", 3, 2), color: "#e9d49a" }), cab = ps1({ map: T("cab", 1, 1), color: "#d99a63" }), top = ps1({ map: T("counter", 4, 1), color: "#cfd2d6" }), tile = ps1({ map: T("tiles", 3, 1) });
    wall.color.multiplyScalar(1.7); box(6, 2.7, 0.1, wall, [0, 1.35, -1.65]); box(0.1, 2.7, 6, wall, [-2.3, 1.35, 1.2]); box(0.1, 2.7, 6, wall, [2.3, 1.35, 1.2]);
    const ceil = box(6, 0.1, 6, ps1({ map: T("wall", 3, 3), color: "#f3efe4" }), [0, 2.75, 1]); ceil.castShadow = false;
    box(4.6, 0.5, 0.02, tile, [0, 1.17, -1.59]);
    // base cabinets, counter, wall cabinets
    const steel = ps1({ color: "#b9bdc2" }), dark = ps1({ color: "#2a2422" });
    for (let i = 0; i < 6; i++) { const x = -1.9 + i * 0.62; box(0.6, 0.76, 0.55, cab, [x, 0.48, -1.32]); box(0.52, 0.66, 0.02, cab, [x, 0.48, -1.035]); box(0.02, 0.12, 0.03, steel, [x + 0.2, 0.7, -1.01]); if (Math.abs(x) > 0.75) { box(0.6, 0.62, 0.34, cab, [x, 2.02, -1.43]); box(0.52, 0.54, 0.02, cab, [x, 2.02, -1.25]); box(0.02, 0.1, 0.03, steel, [x + 0.2, 1.84, -1.23]); } }
    box(3.75, 0.1, 0.5, dark, [-0.35, 0.05, -1.32]); box(3.78, 0.05, 0.66, top, [-0.35, 0.89, -1.28]);
    // window with a garish evening sky
    const sky = canvasTex(64, 64, (g) => { const q = g.createLinearGradient(0, 0, 0, 64); q.addColorStop(0, "#4b3fb8"); q.addColorStop(0.65, "#d77fc9"); q.addColorStop(1, "#ffc27a"); g.fillStyle = q; g.fillRect(0, 0, 64, 64); g.fillStyle = "rgba(255,225,240,.55)"; for (let i = 0; i < 14; i++) g.fillRect(rnd(i) * 64, 8 + rnd(i, 1) * 30, 8 + 16 * rnd(i, 2), 2); g.fillStyle = "#3f7a34"; g.fillRect(0, 54, 64, 10); });
    const win = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.8), new THREE.MeshBasicMaterial({ map: sky })); win.position.set(-0.28, 1.92, -1.59); R.add(win);
    const wt = ps1({ color: "#f4f1e8" }); for (const [w, h, x, y] of [[1.05, 0.06, 0, 0.42], [1.05, 0.06, 0, -0.42], [0.06, 0.9, -0.5, 0], [0.06, 0.9, 0.5, 0], [0.04, 0.8, 0, 0]]) box(w, h, 0.06, wt, [-0.28 + x, 1.92 + y, -1.57]);
    // fridge, sink tap, jars, fruit, clock, hanging lamp
    const fr = ps1({ map: T("wall", 1, 1), color: "#dfeaea" }); box(0.72, 1.15, 0.7, fr, [1.93, 0.62, -1.22]); box(0.72, 0.55, 0.7, fr, [1.93, 1.5, -1.22]); box(0.03, 0.4, 0.04, steel, [1.63, 0.95, -0.85]); box(0.03, 0.25, 0.04, steel, [1.63, 1.45, -0.85]);
    ["#d8433b", "#f0c93d", "#4a90d9"].forEach((c, i) => box(0.09, 0.07, 0.01, ps1({ color: c }), [1.8 + i * 0.13, 1.55 - i * 0.09, -0.865]));
    box(0.5, 0.03, 0.36, steel, [-0.6, 0.92, -1.26]); box(0.03, 0.24, 0.03, steel, [-0.6, 1.03, -1.5]); box(0.03, 0.03, 0.16, steel, [-0.6, 1.14, -1.43]);
    [["#b5462f", 0.16], ["#d9b25f", 0.13], ["#5c7f45", 0.1]].forEach(([c, h], i) => { const j = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.055, h as number, 7), ps1({ color: c as string, flatShading: true })); j.position.set(-1.35 + i * 0.14, 0.915 + (h as number) / 2, -1.42); j.castShadow = true; R.add(j); });
    this.clock = box(0.02, 0.08, 0.02, dark, [1.15, 1.62, -1.55]);
    const face = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.02, 10), ps1({ color: "#fbfbf3" })); face.rotation.x = Math.PI / 2; face.position.set(1.15, 1.6, -1.58); R.add(face);
    // microwave: shell of thin walls, lit cavity, hinged door
    const mw = this.mw = new THREE.Group(); mw.position.set(...MW); R.add(mw); const sh = ps1({ color: "#e7e3d8" });
    this.inside = new THREE.MeshBasicMaterial({ color: "#1a1408", side: THREE.BackSide });
    box(0.58, 0.02, 0.38, sh, [0, 0.16, 0], mw); box(0.58, 0.02, 0.38, sh, [0, -0.16, 0], mw); box(0.02, 0.32, 0.38, sh, [-0.28, 0, 0], mw); box(0.15, 0.32, 0.38, sh, [0.215, 0, 0], mw); box(0.58, 0.32, 0.02, sh, [0, 0, -0.18], mw);
    const cav = new THREE.Mesh(new THREE.BoxGeometry(0.385, 0.285, 0.31), this.inside); cav.position.set(-0.07, 0, 0); mw.add(cav);
    const pad = canvasTex(32, 64, (g) => { g.fillStyle = "#26272b"; g.fillRect(0, 0, 32, 64); g.fillStyle = "#39ff6a"; g.font = "bold 13px monospace"; g.fillText("0:07", 1, 14); for (let y = 0; y < 4; y++) for (let x = 0; x < 3; x++) { g.fillStyle = "#aab"; g.fillRect(3 + x * 9, 22 + y * 9, 7, 6); } g.fillStyle = "#d8433b"; g.fillRect(3, 58, 25, 5); });
    const pm = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.27), new THREE.MeshBasicMaterial({ map: pad })); pm.position.set(0.215, 0, 0.192); mw.add(pm);
    this.plate = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.13, 0.012, 12), ps1({ color: "#bcd6e2", emissive: "#40340f" })); this.plate.position.set(-0.07, -0.13, 0); mw.add(this.plate);
    const eg = new THREE.SphereGeometry(0.05, 9, 7); { const p = eg.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i); p.setY(i, y * (y > 0 ? 1.5 : 1.1)); } eg.computeVertexNormals(); }
    const em = canvasTex(32, 32, (g) => { g.fillStyle = "#edc39a"; g.fillRect(0, 0, 32, 32); for (let i = 0; i < 60; i++) { g.fillStyle = "rgba(140,80,45,.35)"; g.fillRect(rnd(i) * 32, rnd(i, 1) * 32, 1, 1); } });
    this.egg2 = new THREE.Mesh(eg, ps1({ map: em, emissive: "#5a3a10" })); this.egg2.position.set(-0.07, -0.07, 0.02); mw.add(this.egg2);
    this.egg = new THREE.Mesh(eg, ps1({ map: em })); this.egg.castShadow = true; R.add(this.egg);
    this.door.position.set(-0.29, 0, 0.195); mw.add(this.door);
    for (const [w, h, x, y] of [[0.43, 0.04, 0.215, 0.145], [0.43, 0.04, 0.215, -0.145], [0.04, 0.32, 0.02, 0], [0.05, 0.32, 0.405, 0]]) box(w, h, 0.03, sh, [x, y, 0], this.door);
    const mesh = canvasTex(64, 64, (g) => { g.fillStyle = "rgba(20,16,10,.42)"; for (let y = 0; y < 64; y += 4) for (let x = 0; x < 64; x += 4) g.fillRect(x, y, 2, 2); }); mesh.repeat.set(2.4, 1.8);
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.36, 0.26), new THREE.MeshBasicMaterial({ map: mesh, transparent: true, side: THREE.DoubleSide, depthWrite: false })); gl.position.set(0.2, 0, 0.005); this.door.add(gl);
    box(0.02, 0.2, 0.03, steel, [0.4, 0, 0.03], this.door);
    // the man
    this.actor = new Character(gltf, tx); this.rig = this.actor.rig; this.man = this.actor.group; R.add(this.man);
    // blast: shell, yolk and white chunks, smoke, flash
    this.bits = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(0.03), ps1({ flatShading: true }), 170); this.bits.frustumCulled = false; this.bits.castShadow = true;
    const cols = ["#ffc21a", "#ffb000", "#fff6dc", "#edc39a"].map((c) => new THREE.Color(c)); for (let i = 0; i < 170; i++) this.bits.setColorAt(i, cols[i % 4]); R.add(this.bits);
    const st = canvasTex(32, 32, (g) => { for (let i = 0; i < 260; i++) { const a = rnd(i) * 6.28, r = 15 * Math.sqrt(rnd(i, 1)); g.fillStyle = `rgba(245,240,225,${0.75 * (1 - r / 16)})`; g.fillRect(16 + Math.cos(a) * r, 16 + Math.sin(a) * r, 3, 3); } });
    for (let i = 0; i < 14; i++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: st, transparent: true, depthWrite: false })); this.smoke.push(s); R.add(s); }
    const star = canvasTex(64, 64, (g) => { g.translate(32, 32); [["#ff7a1a", 31], ["#ffd21a", 24], ["#fffbe0", 15]].forEach(([c, r]) => { g.fillStyle = c as string; g.beginPath(); for (let i = 0; i < 24; i++) { const a = (i / 24) * 6.283, q = (r as number) * (i % 2 ? 0.55 : 0.8 + 0.2 * rnd(i)); g.lineTo(Math.cos(a) * q, Math.sin(a) * q); } g.fill(); }); });
    this.flash = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: star, transparent: true, depthWrite: false })); R.add(this.flash);
    // lights
    R.add(new THREE.HemisphereLight("#fff4e0", "#8a7a86", 1.7));
    const sun = new THREE.DirectionalLight("#ffe6b8", 2.6); sun.position.set(-1.6, 2.65, 2.6); sun.target.position.set(0.2, 0.7, -0.8); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -0.002; sun.shadow.normalBias = 0.02;
    const sc = sun.shadow.camera; sc.left = sc.bottom = -2.4; sc.right = sc.top = 2.4; sc.near = 0.1; sc.far = 8; R.add(sun, sun.target);
    ceil.castShadow = false; this.lamp = new THREE.PointLight("#ffb52e", 0, 1.6, 1.6); this.lamp.position.set(MW[0] - 0.07, MW[1] + 0.05, MW[2] + 0.3); this.boom = new THREE.PointLight("#ffa030", 0, 5, 1.4); this.boom.position.set(MW[0], MW[1] + 0.1, MW[2] + 0.5); R.add(this.lamp, this.boom);
  }
  /** cut = optional camera override, called once the man is posed */
  update(f: number, cam: THREE.PerspectiveCamera, cut?: () => void, act?: () => void) {
    const A = f < B, C = f >= 100, t = f / 30, e = f - BOOM, k = c01(e / 9);
    // ---- camera: handheld-ish push in, macro on the microwave, wide on the blast ----
    let p: V, l: V, fov: number;
    if (A) { const u = sm(f / 58); p = mv([-0.45, 1.35, 1.75], [0.02, 1.5, 0.5], u); l = mv([-0.05, 1.15, -0.4], [0.03, 1.4, -0.4], u); fov = 52; }
    else if (!C) { const u = sm((f - B) / 40); p = mv([0.12, 1.2, -0.42], [0.31, 1.08, -0.68], u); l = mv([0.38, 1.08, -1.28], [0.35, 1.05, -1.28], u); fov = 48; }
    else { const u = sm((f - 106) / 16), v = sm((f - 119) / 13); p = mv(mv([-0.05, 1.45, 0.85], [0.35, 1.9, 1.5], u), [0.02, 0.86 - 0.004 * Math.max(0, f - 132), -0.36], v); l = mv(mv([0.1, 1.33, -0.8], [0.02, 0.5, -0.25], u), [-0.04, 0.15, -0.5], v); fov = mix(60, 50, v); }
    const sh = e >= 0 ? 0.07 * Math.exp(-e / 7) : 0.004; p = [p[0] + sh * 0.6 * Math.sin(f * 2.7), p[1] + sh * Math.cos(f * 3.3), p[2]];
    if (f >= 88 && !C) p[0] += 0.006 * Math.sin(f * 3.1);
    cam.position.set(...p); cam.up.set(0, 1, 0); cam.lookAt(...l); cam.fov = fov; cam.near = 0.03; cam.far = 20; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    // ---- the man ----
    this.man.visible = A || C; const g = Math.sin(t * 7);
    if (act) { this.man.visible = true; act(); } else {
    if (!act) this.actor.setFace(faceAt(f));
    if (A) {
      this.man.position.set(0, 0, -0.45); this.man.rotation.set(0, 0, 0);
      const no = 0.14 * Math.sin(t * 9) * sm((f - 6) / 8) * (1 - sm((f - 34) / 8));
      this.rig.pose({ chest: [0.03, 0.05 * g, 0.02 * Math.sin(t * 3)], head: [0.04, no, 0.04 * g], jaw: [0, 0, 0] },
        { uparmL: [0.32, -0.9, 0.28], loarmL: [-0.28, 0.32, 0.92], uparmR: [-0.5, -0.78, 0.2], loarmR: [-0.25 + 0.12 * g, 0.72 + 0.12 * g, 0.6], uplegL: [0.1, -1, 0.02], lolegL: [0.03, -1, -0.02], uplegR: [-0.1, -1, 0.02], lolegR: [-0.03, -1, -0.02] });
    } else {
      // startled, then thrown back with flailing limbs
      const s = k * k * (3 - 2 * k), air = e > 0 ? Math.max(0, 0.5 * Math.sin(Math.min(1, e / 20) * Math.PI)) : 0, fall = sm(e / 20), w = Math.sin(f * 1.1) * (1 - fall) * k;
      this.man.position.set(mix(-0.16, -0.05, fall), air * 0.5 + 0.11 * fall, mix(-0.5, 1.05, fall)); this.man.rotation.set(-1.42 * fall, 0.12 * (1 - fall), 0, "YXZ");
      const a = (d: V, b: V) => mv(d, b, s);
      this.rig.pose({ head: [0.12 * s, 0, 0.2 * w + (e < 0 ? 0.05 * Math.sin(f * 2) : 0)], jaw: [0, 0, 0], chest: [0.12 * (1 - s) - 0.25 * s, 0, 0] },
        { uparmL: a([0.25, -0.95, 0.15], [0.85, 0.45 + 0.4 * w, 0.2]), loarmL: a([0.1, -0.7, 0.7], [0.55, 0.85, 0.1 + 0.4 * w]), uparmR: a([-0.25, -0.95, 0.15], [-0.85, 0.45 - 0.4 * w, 0.2]), loarmR: a([-0.1, -0.7, 0.7], [-0.55, 0.85, 0.1 - 0.4 * w]),
          uplegL: a([0.1, -1, 0], [0.35, -0.8, 0.5 + 0.5 * w]), lolegL: a([0.02, -1, 0], [0.2, -0.95, -0.15]), uplegR: a([-0.1, -1, 0], [-0.35, -0.8, 0.5 - 0.5 * w]), lolegR: a([-0.02, -1, 0], [-0.2, -0.95, -0.15]) });
    }
    }
    this.root.updateMatrixWorld(true);
    cut?.();
    this.egg.visible = A && !act; if (A) { this.rig.bones.handL.getWorldPosition(this.egg.position); this.egg.position.add(new THREE.Vector3(-0.03, 0.062, 0.085)); this.egg.rotation.set(0, 0, 0.12 * g); this.egg.scale.setScalar(0.72); }
    // ---- microwave ----
    const on = f >= B - 4 && e < 0, buzz = sm((f - 80) / 22); this.inside.color.set(on ? "#ffc648" : e >= 0 ? "#5a3a12" : "#1a1408").multiplyScalar(on ? 0.85 + 0.15 * Math.sin(f * 1.9) : 1);
    this.lamp.intensity = on ? 0.22 : 0; this.boom.intensity = e >= 0 ? 16 * Math.exp(-e / 5) : 0;
    this.egg2.visible = !A && e < 0; this.egg2.rotation.y = this.plate.rotation.y = t * 3; this.egg2.scale.setScalar(1 + 0.32 * buzz + 0.05 * buzz * Math.sin(f * 2.4)); this.egg2.position.x = -0.07 + 0.012 * buzz * Math.sin(f * 3.7); this.egg2.rotation.z = 0.3 * buzz * Math.sin(f * 2.9);
    (this.egg2.material as THREE.MeshLambertMaterial).emissive.setRGB(0.12 + 0.5 * buzz, 0.05 + 0.08 * buzz, 0.01);
    this.door.rotation.y = e >= 0 ? -2.2 * sm(e / 4) + 0.25 * Math.exp(-e / 8) * Math.sin(e * 0.9) : 0;
    // ---- blast ----
    const o = new THREE.Object3D(); this.bits.visible = e >= 0;
    if (e >= 0) { const s = e / 30; for (let i = 0; i < 170; i++) { const a = (rnd(i, 1) - 0.5) * 2.6, sp = 1.3 + 3.2 * rnd(i, 2), vy = 0.4 + 3.4 * rnd(i, 3); let y = MW[1] + vy * s - 4.6 * s * s; const x = MW[0] + Math.sin(a) * sp * s, z = MW[2] + 0.25 + Math.cos(a) * sp * s; const g0 = y < 0.012; y = Math.max(0.012, y); o.position.set(x, y, Math.min(z, 3)); o.rotation.set(g0 ? 0 : f * 0.4 + i, i, g0 ? 0 : f * 0.3); const q = 0.5 + 1.1 * rnd(i, 4); o.scale.set(q, g0 ? q * 0.25 : q, q); o.updateMatrix(); this.bits.setMatrixAt(i, o.matrix); } this.bits.instanceMatrix.needsUpdate = true; }
    this.smoke.forEach((s, i) => { s.visible = e >= 0; const u = e / 42, a = rnd(i, 7) * 6.28; s.position.set(MW[0] + Math.cos(a) * 0.5 * u + (rnd(i, 8) - 0.5) * 0.2, MW[1] + 0.1 + (0.35 + 0.9 * rnd(i, 9)) * u, MW[2] + 0.35 + 0.5 * u * rnd(i, 6)); s.quaternion.copy(cam.quaternion); s.scale.setScalar(0.22 + 0.75 * Math.sqrt(Math.max(0, u))); (s.material as THREE.MeshBasicMaterial).opacity = 0.8 * c01(1.15 - u); });
    this.flash.visible = e >= 0 && e < 6; this.flash.position.set(MW[0] - 0.05, MW[1], MW[2] + 0.45); this.flash.quaternion.copy(cam.quaternion); this.flash.rotateZ(f); this.flash.scale.setScalar(0.7 + 0.28 * Math.max(0, e));
  }
}
const CAPS: Caption[] = [[2, 28, "never put"], [28, 58, "a whole egg in here"], [62, 82, "cause the steam"], [82, 101, "has nowhere to go"], [106, 126, "so you basically made"], [126, 150, "a breakfast grenade"]];
export const TEX = ["wall", "cab", "counter", "tiles"], make = (g: THREE.Object3D, tx: Record<string, THREE.Texture>) => new Scene(g, tx);
export const Egg: React.FC = () => <Stage make={make} textures={TEX} captions={CAPS} />;
