# Lautan jagung (versi Indonesia)

Kode film pendek vertikal: 1080x1920, 30 fps, 2062 frame, komposisi `TombolHijau`.

Repositori ini publik, jadi rekaman suara, naskah (`public/words.json`, `papan.json`),
foto wajah, dan model karakter sengaja tidak disimpan di sini. Semuanya ada di
berkas zip proyek. Salin `public/`, `foto/`, `sfx/`, dan `rekaman/` dari zip itu
ke folder ini sebelum merender:

    COMP=TombolHijau node tools/render.mjs video out/final_silent.mp4 4
    python3 sfx_film.py
    python3 tools/mix.py public/voice.wav out/sfx.wav
    bash tools/finish.sh out/final_silent.mp4 out/final.mp4 out/mix.wav
