// Worked hook (4 s): ONE thing at a time, and the camera points at it. Macro of a rattling egg, crash zoom OUT to show who and where,
// blast, crash zoom IN to a face that does not care, an egg lands on his beanie, a blink, a side-eye.
import React from "react"; import * as THREE from "three";
import { anatomy } from "./body";
import { Caption, SceneLike, Stage } from "./Stage"; import { Scene, TEX } from "./Egg"; import { film, lint, Shot, shotAt } from "./camera"; import { headOf, probe, ps1 } from "./kit"; import { A, applyPose, Cue, O, perform } from "./actions";
const ZOOM1 = 8, BOOM = 22, ZOOM2 = 46, PLOP = 66, LOOK = 88, EVENTS = [BOOM, PLOP, LOOK];
const CUES: Cue[] = [
  { at: -20, hip: [-0.14, 0.95, -0.7], act: A.idle() },
  { at: BOOM, act: A.shove([-1, 0, 0.35], 0.12), blend: 2 },
  { at: 48, act: A.idle(), blend: 8 },
  { at: PLOP, act: (t) => ({ rot: { neck: [0.08 * Math.exp(-t * 7), 0, 0], head: [0.13 * Math.exp(-t * 7) * Math.cos(t * 16), 0, 0] } }), blend: 1 },
  { at: PLOP + 9, act: A.idle(), face: "blink", blend: 1 }, { at: PLOP + 13, act: A.idle(), blend: 1 },
  { at: LOOK, act: A.glance(0.34, 0), blend: 4 },
  { at: 106, act: A.idle(), face: "sulk", blend: 6 },
];
const SHOTS: Shot[] = [
  { from: 0, to: 42, move: "crashOut", hit: ZOOM1, zoom: 0.24, start: [0.35, 1.04, -1.2], at: [0.08, 1.2, -0.7], dist: 2.4, pitch: 4, fov: 52, needs: "body", shakes: [[BOOM, 0.018]] },
  { from: 42, to: 120, move: "crashIn", hit: ZOOM2, zoom: 0.4, start: [-0.1, 1.3, -0.65], at: [-0.26, 1.5, -0.6], dist: 1.95, pitch: -3, yaw: 5, fov: 46, needs: "face", kicks: [[PLOP, 0.09]] },
];
const CAPS: Caption[] = [[0, 30, "this guy microwaved"], [34, 60, "one single egg"], [66, 88, "and physics"], [88, 120, "took it personally"]];
class Hook implements SceneLike {
  s: Scene; root: THREE.Object3D; egg = new THREE.Group(); mw0: THREE.Vector3;
  constructor(man: THREE.Object3D, tx: Record<string, THREE.Texture>) { this.s = new Scene(man, tx); this.root = this.s.root; this.mw0 = this.s.mw.position.clone();
    const w = new THREE.Mesh(new THREE.SphereGeometry(0.036, 9, 6), ps1({ color: "#fff8e6" })), y = new THREE.Mesh(new THREE.SphereGeometry(0.018, 9, 7), ps1({ color: "#ffb20f", emissive: "#5a2a00" })); w.scale.set(1.15, 0.9, 0.22); y.position.z = 0.012; y.scale.z = 0.75; this.egg.add(w, y); this.root.add(this.egg);
    const e = lint(SHOTS, CAPS[0][0], EVENTS); if (e.length) console.error("LINT " + e.join("; ")); }
  update(f: number, cam: THREE.PerspectiveCamera) {
    const r = f < BOOM ? O.rattle((f + 6) / 30, (BOOM + 6) / 30, 0.02) : [0, 0, 0]; this.s.mw.position.copy(this.mw0).add(new THREE.Vector3(...r));
    this.s.update(104 - BOOM + f, cam, () => film(shotAt(SHOTS, f), f, cam), () => applyPose(this.s.actor, perform(CUES, f)));
    const t = (f - PLOP) / 30, on = this.s.actor.hatFront.getWorldPosition(new THREE.Vector3()), q = O.squash(t, 0.45); this.egg.visible = f >= PLOP - 6; if (t < 0) on.y += 0.9 * (-t / 0.2) ** 1.4;
    this.egg.position.copy(on); this.egg.quaternion.copy(headOf(this.s.actor).q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -0.3)); this.egg.scale.set(q[0], q[0], t < 0 ? 2 : q[1]);
  }
  probe(f: number, cam: THREE.PerspectiveCamera) { const s = shotAt(SHOTS, f); return probe(f, this.s.actor, cam, { id: SHOTS.indexOf(s), needs: f < ZOOM1 + 4 || (f >= 42 && f < ZOOM2 + 5) ? "none" : s.needs, events: [...EVENTS, ZOOM1, ZOOM2], bad: anatomy(this.s.actor) }, [this.egg]); }
}
export const EggHook: React.FC = () => <Stage make={(m, t) => new Hook(m, t)} textures={TEX} captions={CAPS} />;
