ULANG
Biggest weakness: at 1.0-1.4 s only the glass and a bare wall are in the picture, and after the blow the emperor is a skirt and two feet until 2.5 s.

This list follows the user's directions for hook A (relayed by the main session): keep the ride beside the glass, one single take, medium shot of the emperor from the front on "tetapi bukannya pecah", zoom on the glass and transition out of it into "Kemudian dia mengambilnya". It replaces my first list.

Weighing the viewers
- 9 of 10 name the fast flight or the fast lens as the reason to go, 3 of them (3, 9, 10) the empty wall. The ride stays; it gets shorter and slower, and somebody is always in it.
- 4 believe the glass hits a guard's head or face (2, 7, 10; viewer 3 "towards the face"). It now passes above his helmet.
- What holds: it dents, and "is the emperor angry". The dent comes 10 frames earlier, his angry face before 90.
- Not followed: cartoon, game look, history lesson (taste); the beanie (user's rule).

The coordinator's idea for the transition: YES, with two changes.
a) Not over the rim. The lens would have to look down and then up again, about 115 degrees in 10 frames, that makes dizzy. It goes straight on through the dented wall (green fills the picture for 2-3 frames) and then only tilts up.
b) No half turn inside the glass, and HIS face is seen through the OPENING, not through the green wall (two walls and the dent would make it dark and bent). For this the lens goes on circling in the same direction during the zoom (180 to 270 degrees), and HE squats down on the far side of the glass. So he is seen coming, and he is straight ahead when the lens is inside.

Actions: 0 throw | 18 spears clash too late | 38 blow and dent | 52 emperor lands from his jump (the only joke) | 60-74 he squats to the glass | 80 he looks up, angry | 112 his finger makes the glass turn | 134-146 HE squats down behind it | 164 HIS hand closes | 166-183 he lifts it.

All numbers are calculated, not rendered. Look at stills 0, 10, 18, 24, 29, 31, 33, 38, 46, 56, 66, 74, 84, 104, 118, 131, 140, 145, 150, 155, 162, 183 before the full render and correct by a few centimetres. Axes and keys as in `Terbang`.

1. (user) 0-183: one take. `cuts` = [0], delete branch B (f >= 98) and its keys. One `lensa` call with all keys:
   - Ride: [0, -0.04,1.38,0.75, 0.74, 0,-12,62,4] [10, -0.05,1.50,1.62, 1.15, 10,-9,62,4] [18, -0.03,1.50,2.36, 1.7, 22,-12,62,3] [26, -0.04,1.28,2.97, 1.8, 50,-17,62,1] [33, -0.02,0.90,3.65, 1.97, 78,-7,62,0]
   - Only turning round emperor and glass: [38, 0,0.75,3.95, 1.95, 95,-4,62,0] [46, 0,0.84,3.98, 1.8, 118,-6,62,0] [56, 0,0.70,3.95, 1.65, 142,-4,59,0] [66, 0,0.58,3.95, 1.5, 164,-3,55,0]
   - Medium shot from the front: [74, 0,0.51,3.95, 1.4, 180,-2,52,0] [104, 0,0.47,3.92, 1.2, 186,-2,52,0]
   - Zoom on the glass: [118, 0,0.30,3.86, 0.85, 214,0,52,0] [131, 0,0.17,3.81, 0.58, 246,4,50,0] [145, 0,0.15,3.80, 0.36, 270,3,52,0]
   - Into the glass and up: [150, 0.28,0.13,3.80, 0.4, 270,0,58,0] [155, 0.336,0.28,3.80, 0.4, 270,-30,64,0] [162, 0.178,0.423,3.80, 0.4, 270,-62,70,0]
   - From 162 the lens is fixed in the glass: its target is the value of 162 plus the way the glass has moved. At 183 that is [183, 0.298,0.823,3.80, 0.4, 270,-62,70,0].
   - Shakes [18, 0.02] [38, 0.045], kick [38, 0.06]. `hentak` = [18, 38, 52, 112, 164].

2. (viewers + director) 0-38, the ride: 3 m instead of 4.9 m, slower, never only a wall.
   - Emperor from z 6.0 to z 4.2, landing point (0, 0.12, 3.8), guards at z 2.1 (x +-0.78 as now, spears and sparks 0.2 m nearer too). Then the first guard is still at the right edge when the emperor comes in at the left, at about f31.
   - TB = [0, -0.12,1.55,0.75] [10, -0.10,1.68,1.66] [18, -0.08,1.76,2.36] [26, -0.05,1.50,2.96] [33, -0.02,0.83,3.46] [38, 0,0.12,3.80].
   - Half a turn only: heading = 2.6 + PI * (f / 38 - 1).
   - At f22-27 the lens is low (y about 0.75) and the glass passes ABOVE the crest of the first guard, with a gap. His head follows it upwards. If they still touch in still 24, lift the glass, do not turn the lens.

3. (viewers + director) 38-60, blow and jump: the dent at 38 instead of 48, the emperor whole in the picture, with his face.
   - Tilt 0.95 at f0, 0.4 at f18, 1.15 at f38: it strikes the marble with its belly. `dent(f, 38)`. From 38 to 46 it hops upright: tilt 1.15 to 0, y = 0.12 + 0.10 * sin(PI * (f - 38) / 8). Then it stands and wobbles out, heading 2.6. Dust at (0, 0, 3.8), start 38.
   - Emperor: hem up 22-34, head follows the glass down; jump 41-52, highest at 46, 0.20 m instead of 0.30, lands on tiptoe at z 4.3.
   - Faces: [0 flat] [26 shock] [39 gape] [54 shock] [80 angry]. No blink between 26 and 104.

4. (user + viewers) 60-104, "tetapi bukannya pecah": medium shot from the front. The glass stands below in front of him with the dent to the lens, his face large above it.
   - 60-74 he squats, knees wide, feet at (+-0.17, 0.075, 4.3), hem length 1.0, with `muka` his face to (0, 0.86, 4.16). Start P = the face position measured at f59, so that nothing jumps. No more bowing with the toga as a white ball in front of him.
   - 60-78 he looks at the glass. At 80 the head comes up and he looks angrily just past the lens, to where HE stands. That is the question that held the viewers, seen before 90 and not answered.
   - He faces -z and the sun is behind him: add one warm light without shadow from (-1, 1.6, -1) towards (0, 0.8, 4.2), strength about 0.9, so that his eyes are readable.
   - The caption stands between chin and rim, never on the dent.

5. (user + director) 104-146, "gelas itu justru penyok": the zoom.
   - 104-112 the emperor's index finger comes from behind to the rim at (0.05, 0.25, 3.88) and pushes at 112. The glass turns on its base, heading 2.6 to 4.4 from 112 to 136, slowing down, with a small wobble. So the dent goes with the lens and is fully seen on "penyok" (131-145). He takes the hand back by 122 and leans back, face to (0, 1.0, 4.35) by 138.
   - HE and guard 2 change their places while they are behind the lens (between 60 and 100). HE stands at (0.56, 0, 3.66), yaw -PI/2, the guard behind him at (1.45, 0.93, 3.35) with the spear point 10 cm behind his neck. That says how he got here: he was brought.
   - 134-146 HE squats down on the far side of the glass, flat face, seen behind and through it: feet (0.56, 0.075, 3.66 +- 0.17), knees wide, face with `muka` to (0.26, 0.80, 3.80). The spear point follows him.

6. (user + director) 146-183, "Kemudian dia mengambilnya": out of the zoom into the glass.
   - 146-153 the lens goes through the dented wall. 153-162 it tilts up: the round bright rim frames HIS large face looking down into the glass.
   - 156-164 his right hand comes from the left side of the picture and closes round the outside: hand (0.04, 0.13, 3.68), bar (0, 1, 0), palm (0, 0, 1), grip about 0.5. The fingers are seen through the green wall.
   - 166-183 he lifts: glass from (0, 0.12, 3.80) to (0.12, 0.52, 3.80), upright. Lens, hand and face (to 0.38, 1.20, 3.80) move with it, so the face stays in the opening and the hall sinks away around it.
   - Lens inside at about (-0.01, 0.07, 3.80), near plane 0.02. If the inner side of the dent cuts into the picture in still 155 or 162, move the lens 2 cm towards HIM.

7. (director + viewer of hook C) Set, sound, glass.
   - Move 1.8 m nearer (z minus 1.8): throne group, last pair of pillars, back wall, banner, sun and its target. Carpet: 1.2 x 7.2, middle z -0.35, repeat 8, so it ends at z 3.25 and the glass hits bare marble.
   - Sounds: spears 18, glass 38, landing 52, a light glass ring 112, hand on glass 164. The voice stays as it is.
   - Glass instead of plastic bucket: colour "#8fe0d4", emissive "#0a2a2a", specular "#ffffff", shininess 160; opacity back 0.14 / 0.62 instead of 0.30 / 0.80, front 0.18 / 0.80 instead of 0.36 / 0.95. Bright rim and dark fold stay. This also keeps the view from inside bright.

For the test of 0-90 orders 1-4 and 7 are enough. Judge the stills of 5 and 6 before rendering 90-183.
Rules checked: 4 actions before 67, at least 14 frames apart, first surprise at 18, one joke before the full stop, no change of clip in 0-183, close-up at 0, shakes at 18 and 38, no blood, no labels, words and voice untouched. The turn goes in one direction from 0 to 270 degrees and never back. Nothing needs a new permission.
