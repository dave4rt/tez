# Film "helm luar angkasa" (lung explode), bahasa Inggris
Pemilik sedang pergi (28 Des 2026, 19:04 WIB). Kata-katanya: "gunakan visual hook yang sudah ada namun sesuaikan lagi temponya dengan narasi bahasa inggris, selebihnya jangan minta persetujuan saya apapun". Limit reset 19:30 WIB.
Aturan: skill 3D Lowpoly 1.25.0 (SKILL.md, reference/). Video selalu HD tanpa kompresi. Nama channel ShowerThinkerz (narasi Inggris). Kirim ke pemilik dalam bahasa Indonesia sederhana.

## Bahan
- rekaman.mp3 = voice-over pemilik, sudah dibersihkan: public/voice.wav, public/words.json (30,3 detik)
- Hook lama: src/H2.ts (dari lima-hook), 150 gambar, dibuat untuk kata Indonesia; disetel ulang ke kata Inggris dengan peta waktu, gambarnya tidak diganti
- Tugas terjadwal "Lanjutkan film helm luar angkasa" dihapus setelah film final terkirim

## Langkah
1. [selesai] proyek dibuat, suara dibersihkan
2. [selesai] keputusan.md = pakai; masukan narator di out/narasi/masukan.md
3. [selesai bangun] hook disetel ulang, perintah sutradara dijawab
4. [selesai] papan.json 0 salah, sutradara dijawab
5. [jalan] semua adegan di src/Film.tsx (komposisi FilmHelm, KaitHelm); render draft, check.py
6. [ ] sutradara (stage cek) sampai YA, uji 10 penonton
7. [ ] suara, mix, kirim HD ke pemilik, hapus tugas terjadwal
