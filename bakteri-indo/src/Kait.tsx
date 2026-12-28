import React from "react"; import { lines } from "./Teks"; import { Stage } from "./Stage"; import { TEXRS } from "./RS"; import { KaitA as A } from "./KaitA"; import { KaitB as B } from "./KaitB"; import { TEXLAB } from "./Lab"; import { KaitC as C, TEXC } from "./KaitC"; import { KaitD as D, TEXD } from "./KaitD"; import { KaitE as E, KaitF as F } from "./KaitE"; import words from "../public/words.json"; import type { Word } from "./kit";
export const PHR: [number, string][] = [[2, "dokter ini"], [2, "memasukkan selang"], [3, "ke perut pasiennya"], [3, "untuk mengambil bakteri"], [2, "lalu mencampurnya"], [4, "ke dalam segelas kaldu"], [3, "untuk dia minum"]];
const CAPS = lines(words as Word[], PHR);
export const KaitA: React.FC = () => <Stage outfit="bedah" extras={["pasien_short02"]} make={(m, t, x) => new A(m, x[0], t)} textures={TEXRS} captions={CAPS} />;
export const KaitB: React.FC = () => <Stage outfit="bedah" extras={["pasien_short02"]} make={(m, t, x) => new B(m, x[0], t)} textures={[...new Set([...TEXRS, ...TEXLAB])]} captions={CAPS} />;
export const KaitC: React.FC = () => <Stage outfit="bedah" extras={["mandi_short02"]} make={(m, t, x) => new C(m, x[0], t)} textures={TEXC} captions={CAPS} />;
export const KaitD: React.FC = () => <Stage outfit="bedah" extras={["mandi_short02"]} make={(m, t, x) => new D(m, x[0], t)} textures={TEXD} captions={CAPS} />;
export const KaitF: React.FC = () => <Stage outfit="bedah" extras={["mandi_short02"]} make={(m, t, x) => new F(m, x[0], t)} textures={[...new Set([...TEXD, ...TEXRS])]} captions={CAPS} />;
export const KaitE: React.FC = () => <Stage outfit="bedah" extras={["mandi_short02"]} make={(m, t, x) => new E(m, x[0], t)} textures={TEXD} captions={CAPS} />;
