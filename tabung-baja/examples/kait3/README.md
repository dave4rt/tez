# Three openings that are far apart
One sentence, three places. Model for the hook gate (`reference/HOOK.md`): copy the parts you need, never the scenes themselves.

Run it in a new project:
```
bash tools/new.sh /home/user/x && cd /home/user/x
cp examples/kait3/src/* src/ && cp examples/kait3/public/*.png examples/kait3/public/words.json public/ && cp examples/kait3/sfx_*.py .
```
and register `KaitS`, `KaitT`, `KaitP` from `./Hook3` in `src/Root.tsx` with `durationInFrames={296} fps={60} width={1080} height={1920}`.
- Scenes count in 30 pictures per second also at 60 (`Stage` halves the frame number). `fades={[59]}` = a 0.1 s dissolve at that frame, everything else is a hard cut on the first word of a phrase.
- `Klip.ts`: `Panggung` (one method per clip), `Man` (poses with `upR` for an arm over the head and `roll` for the hips), `cam()` with keys.
- `ia()` = the lens dives into the cat's pupil, `lemah()` = he as the cat sees him, inside its iris. This is the epic transition at the end of the hook.
- Check: `COMP=KaitS bash tools/probe.sh`, then `HANYA=wajah python3 tools/cek60.py out/x.mp4`. Drops that run over his face are reported as a glitch: look at `out/wajah_salah.jpg`.
- `outfit="mandi"`: bare chest, orange swimming shorts, barefoot, beanie on.

## The whole film (kucing mandi, 23.7 s, 27 Dec 2026)
The finished film with sound: `reference/kucing_mandi.mp4` in the skill folder.
`src/Film7.tsx` = the opening that won (door, `Kait` "P") + one clip per phrase (`src/Mandi7.tsx`, variant "H"), storyboard `papan.json`, sounds `sfx_film.py`. Register `FilmMandi` from `./Film7` as `Film` with `durationInFrames={1422} fps={60}`.
- The last word ("jadi") already shows the first picture again: `Film7` plays the hook with frame minus END there, so the film loops.
- **Approved by the user, do not change: `seret()`**, the small cat drags the stiff man out of the bathroom to save him ("sangat bagus dan lucu").
- `kepalaShower()`, `pancur()` (water beside and behind him), `guyur()` (all jets on his head, foam goes), `joget()` + `campur()` (from any pose into the dance), `ombak()` (the bathroom as a dark sea in the head of the cat).
- The variants A to G in `Mandi7.tsx` are the old openings with a dipper that failed the test. Do not use them.
- The voice is not in here: `words.json` has the times of the words.

**Do not copy the walk of this film:** both `strut()` calls in `Mandi7.tsx` have `sway: 0` (a plain walk). That was a mistake. Leave `sway` out (= 1, the funny walk); it does not count as the joke (user's rule, `SKILL.md`).
