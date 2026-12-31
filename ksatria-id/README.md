# Jousting film (Indonesian), three.js, semi-realistic
1626 pictures, 30 a second. Parts: `hook_a` 0-171 and 1616-1626, `pagi` 171-489, `kamar` 489-660 and 1431-1527, `siang` 660-1062, `serang` 1062-1431, `akhir` 1527-1616.
`pub/`: three people (MakeHuman, CC0, faces of nobody). Horses, knights, helmet: `../gudang-objek/kuda-ksatria` (credits there). Narration, times of the words and pictures of real people are not stored here; the nobleman of the finished film has another head than `bangsawan.glb`.
`hd_bagian.sh hd <entry>:<from>-<to> ...` draws the pictures, `gabung.sh out/hd out/film.mp4` joins them with the sound.
