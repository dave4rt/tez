# Gudang objek

Pakaian, hewan dan benda yang sulit dibuat, siap dipakai lagi di film berikutnya. Cari dulu di sini sebelum membuat yang baru: `python3 tools/gudang.py cari <kata>`.

## kuda-ksatria
Kuda berpelana yang berlari, dua ksatria berzirah, tombak, perisai yang pecah

![kuda-ksatria](kuda-ksatria/gambar.jpg)

Versi 2: kuda abu belang berlumpur, zirah usang, tenda kain, penunggang berguncang di pelana, mata di balik celah helm (mataDalam, model MakeHuman CC0, bukan orang nyata). Perisai 17 atau 31 kepingan. Kuda putih/hitam: derap sungguhan, melompat, berdiri dengan kaki belakang, leher dan ekor bergerak. Ksatria perak-biru dan hitam-merah, tangan memegang apa saja, helm bisa dilepas. Tombak tiga ruas yang bisa patah, umbul-umbul, perisai 17 kepingan. Rumput, debu, gumpalan tanah, serpihan kayu. Contoh: hook_a.ts pagar hancur, tenda, tiang bendera; hook_b.ts sungai pagi, cipratan, lumpur di lensa; hook_c.ts malam bersalju, obor dan api, pandangan dari dalam helm, tudung rantai, jejak tapal.

**Cara pakai:** import { muat, penunggang, naiki, waktu, Butir, Asap, rumput } from './turnamen'; const B = await muat(), D = penunggang(B, scene, 'dia'); tiap gambar naiki(D, { p, yaw, fase, tombak }). Lihat uji_kuda.ts dan contoh/*.ts. Tekstur dan HDR dari dl.polyhaven.org (CC0) ke semi/pub/j/: leafy_grass, brown_mud_03, snow_02, weathered_planks, wood_table_worn, lilienstein, spruit_sunrise, snowy_field, kloppenheim_06. contoh/mesin.ts: mesin dengan pilihan sat (kuat warna) dan butir (butiran film).

File: `turnamen.ts`, `lari.json`, `uji_kuda.ts`, `pub/kuda.glb`, `pub/ksatria.glb`, `contoh/hook_a.ts`, `contoh/hook_b.ts`, `contoh/hook_c.ts`, `buat/gerak_kuda.py`, `buat/tulang_kuda.py`, `buat/ksatria.py`, `pub/pria.glb`, `pub/kulit_pria.jpg`, `pub/mata_gelap.png`, `contoh/mesin.ts`

Sumber (nama wajib ditulis di deskripsi video):
- "Armored Horse" oleh naminoff, CC BY 4.0, https://sketchfab.com/3d-models/98c3f1c40a6b422dba76bf5403e0a3d8. Diubah: bentuk dibersihkan, rangka baru, ekor dan warna baru
- "Horse Run" oleh Amitesh Nandan, CC BY 4.0, https://sketchfab.com/3d-models/b7421fcc3b9b4065b2b330a3bc7e9a79. Diubah: hanya irama lari yang diukur dan dipindah, modelnya tidak dipakai
- "Armored Guard Knight Rig" oleh DM-913, CC BY 4.0, https://sketchfab.com/3d-models/b7bba7eddb13470b88eb8b24531cb6b3. Diubah: warna, helm, pose dan genggaman
- "Jousting Helmet" oleh The Royal Armoury (Livrustkammaren), CC BY 4.0, https://sketchfab.com/3d-models/a4eea31d9d9441af9434a7da5ae46b54. Diubah: dikecilkan, dipasang di tokoh

## lorong-tikus
Lorong tikus di balik dinding papan, terpotong seperti rumah boneka, dengan papan yang bisa lepas dan perangkap tikus

![lorong-tikus](lorong-tikus/gambar.jpg)

Untuk gaya low poly. LorongTikus.ts: lorong kayu 3,45 m yang terlihat dari samping (lantai, papan bercelah, dinding ujung dengan lubang tikus, langit-langit), papan berlubang satu potong yang bisa dilepas (papanB), palang untuk perangkap (palang), kelas Jebakan (kawat menjepret 0..1). Dasar7.ts: fungsi bantu yang dipakai.

**Cara pakai:** Salin ke src/; butuh Kumis.ts dan contoh/Umum.ts dari objek tukang-cukur, tekstur r7_lemari dan r7_lantai dari template skill (public/). new LorongTikus(root, (n,x,y)=>tekstur); lampu dibuat sendiri, matahari dari kanan atas.

File: `LorongTikus.ts`, `Dasar7.ts`

## tukang-cukur
Toko cukur low poly, kumis kucing yang bisa dipotong, perangkap tikus, pagar yang bisa melengkung

![tukang-cukur](tukang-cukur/gambar.jpg)

Untuk gaya low poly (skill 3d-lowpoly-by-showerthinkerz). Kumis.ts: kumis putih untuk Kucing7 (bergetar, dipotong satu-satu, terbang), gunting dan gunting rumput. contoh/KaitCukur.ts: toko cukur lengkap (tiang berputar, kursi, kain bergaris, mesin cukur, botol, kaleng bedak, awan bedak, papan lantai catur). contoh/Film.ts: kelas Jebakan (perangkap tikus yang menjepret dan tersangkut di jari), KumisBibir (kumis panjang di bibir orang, bisa terlipat), getaran menjalar di satu kumis, jendela akar dan saraf, lorong kayu dalam dinding, papan pagar yang melengkung, kain jemuran yang menutup lensa. baju/: tambalan untuk seragam barber (build_man.py dan kit.ts), modelnya dibuat ulang dengan tools/outfits.sh barber.

**Cara pakai:** Salin ke src/ proyek low poly; butuh Kucing7, Alat, kit, explain, strut, Ternak dari template skill. import { Kumis } from './Kumis'; const k = new Kumis(cat, root); tiap gambar k.set(f, (h) => frame_potong). Baju: patch -p0 tools/build_man.py < baju/build_man.patch, patch -p0 src/kit.ts < baju/kit.patch, lalu outfit='barber'.

File: `Kumis.ts`, `baju/kit.patch`, `baju/build_man.patch`, `contoh/Film.ts`, `contoh/Dasar7.ts`, `contoh/KaitCukur.ts`, `contoh/Umum.ts`
