// The other people of the story. User's rule (28 Dec 2026): they do NOT wear his face. Their faces belong to nobody, they were made by a picture model (reference/NPC.md).
// Load: <Stage extras={["suit_short04@budi", "istri_long01_w@mei"]} ...>: man_<outfit>_<hair>[_w].glb with the face, skin and hair colour of that person. New person: tools/npc.py
import npc from "./npc.json";
export type Npc = { nama: string; wanita: boolean; umur: number; rupa: string; /** 0..1 narrower eyes */ sipit?: number; /** clean smooth cheeks */ mulus?: boolean; /** hair style of the model, "botak" = bald (any model, its hair is hidden) */ rambut: string; /** colour of the hair, 0..1 */ warna: [number, number, number]; /** skin against his skin, linear light, written by tools/npc.py */ kulit: [number, number, number] };
export const NPC = npc as unknown as Record<string, Npc>;
