# examples/helm: "If you open your helmet in space" (31 s, 921 frames, one take per place)
The model for the user's rule of 28 Dec 2026 "same place and same subject = move the camera, no cut". Copy the files into `src/` (`sfx_helm.py` into the project folder), register `FilmHelm` in `Root.tsx`.
| File | What to take from it |
|---|---|
| `Film.tsx` | `I` = first frame of each take (8 instead of 21). `dari(k, A, B)` blends his whole body from pose A to pose B, so no cut is needed between two actions. `lensa()` = one list of camera keys per take. `dunia.rotation.y` turns the whole background behind him: another view without a cut |
| `Ledak.ts` | `Kantong`: a suit that swells part by part with a tight belt, seams and folds, never a ball. `Hancur`: cuts the real pose of one frame into pieces that fly apart (gloves and boots stay whole, no head, no blood) |
| `Dada.ts` | `Panas.nyala()`: he glows red in the normal scene, the glow spreads from a point and gathers in another. `Jendela`, `Bingkai`, `Paru`: round window with lungs. `RonggaMulut`: inside of a mouth |
| `H2.ts` | the hook, the suit (`BajuAngkasa`, `anggota()` = arms and legs swell or sink one by one) |
| `papan.json` | its storyboard: how a glide inside one place is written (`"link": true`) |
| `sfx_helm.py` | sounds, all real CC0 recordings |
The kitchen needs the room textures `tiles`, `counter`, `cab`, `floor2`.
