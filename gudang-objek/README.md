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
