// The whole film "kucing mandi" (712 frames at 30 per second): the opening that passed the viewers (Hook3, the door) + one clip per phrase (Mandi7), all in bathing shorts. The last word runs back into the dark gap of the door.
import React from "react"; import * as THREE from "three"; import { SceneLike, Stage } from "./Stage"; import { CAPS, CUT, FADES, Mandi, TEX_FILM } from "./Mandi7"; import { Kait } from "./Hook3"; import { TEXS } from "./Tempat";
class Film implements SceneLike {
  root = new THREE.Group(); a: Kait; b: Mandi;
  constructor(man: THREE.Object3D, man2: THREE.Object3D, tx: Record<string, THREE.Texture>) { this.a = new Kait(man, tx, "P"); this.b = new Mandi(man2, tx, "H"); this.root.add(this.a.root, this.b.root); }
  kait(f: number) { return f < CUT.sampo || f >= CUT.jadi; }
  update(f: number, cam: THREE.PerspectiveCamera, side = 0) { const k = this.kait(f); this.a.root.visible = k; this.b.root.visible = !k; if (k) this.a.update(f >= CUT.jadi ? f - CUT.END : f, cam, side); else this.b.update(f, cam, side); }
  probe(f: number, cam: THREE.PerspectiveCamera) { return this.kait(f) ? { ...this.a.probe(f >= CUT.jadi ? f - CUT.END : f, cam), f } : this.b.probe(f, cam); }
}
export const FilmMandi: React.FC = () => <Stage outfit="mandi" extras={["mandi"]} make={(m, t, x) => new Film(m, x[0], t)} textures={[...new Set([...TEX_FILM, ...TEXS])]} captions={CAPS} fades={FADES} />;
