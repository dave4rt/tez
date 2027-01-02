// Five hooks of five different films (papan_hook.md). No voice-over: captions from public/words5.json (kata.py)
import React from "react"; import * as THREE from "three"; import { Stage } from "./Stage"; import { lines } from "./Teks"; import words from "../public/words5.json"; import type { Word } from "./kit"; import type { Adegan, Tx } from "./Umum"; import { HOOK1, Zirah } from "./H1"; import { Angkasa, HOOK2 } from "./H2"; import { HOOK3, Lift } from "./H3"; import { HOOK4, Petir } from "./H4"; import { HOOK5, Lava } from "./H5";
const W = words as unknown as Record<string, Word[]>;
type Isi = { id: string; dur: number; K: new (m: THREE.Object3D, x: THREE.Object3D[], t: Tx) => Adegan; tx: string[]; extras?: string[]; outfit?: any; w: string; cap: [number, string][] };
const L: Isi[] = [
  { id: "KaitZirah", dur: HOOK1, K: Zirah, tx: ["h_batu", "h_lantai", "h_papan"], extras: ["jacket_long01"], w: "1", cap: [[2, "jika kamu"], [2, "menembakkan peluru"], [3, "pada baju zirah"], [2, "zaman dahulu"], [3, "kamu mungkin mengira"], [2, "bajunya akan"], [2, "menahan peluru"]] },
  { id: "KaitAngkasa", dur: HOOK2, K: Angkasa, tx: [], w: "2", cap: [[3, "jika kamu membuka"], [1, "helm"], [3, "di luar angkasa"], [2, "air liur"], [2, "di lidahmu"], [2, "akan mendidih"]] },
  { id: "KaitLift", dur: HOOK3, K: Lift, tx: ["h_beton", "h_papan"], outfit: "suit", w: "3", cap: [[2, "jika tali"], [2, "lift putus"], [2, "melompat di"], [2, "detik terakhir"], [2, "tidak akan"], [1, "menyelamatkanmu"]] },
  { id: "KaitPetir", dur: HOOK4, K: Petir, tx: ["h_rumput", "h_lumpur", "h_kulit", "h_papan"], w: "4", cap: [[2, "jika kamu"], [3, "berteduh di bawah"], [2, "pohon saat"], [2, "hujan petir"], [2, "pohon itu"], [2, "bisa meledak"], [2, "seperti bom"]] },
  { id: "KaitLava", dur: HOOK5, K: Lava, tx: ["h_tebing", "h_rumput"], w: "5", cap: [[2, "jika kamu"], [2, "jatuh ke"], [2, "dalam lava"], [2, "kamu tidak"], [2, "akan tenggelam"]] },
];
export const KAIT = L.map((q) => ({ id: q.id, dur: q.dur, C: (() => <Stage extras={q.extras} outfit={q.outfit ?? "sweater"} make={(m, t, x) => new q.K(m, x, t)} textures={q.tx} captions={lines(W[q.w], q.cap)} />) as React.FC }));
