# Galeri lengkap, bagian demi bagian

Tutorial untuk semua isi [AI Video Library](https://github.com/Aaryan6/ai-video-library) karya Aaryan6. Galerinya sudah ikut di folder `toko-contoh/ai-video-library`. Situs aslinya [video.byap.dev](https://video.byap.dev/), panduan aslinya (bahasa Inggris) di [halaman Guide](https://video.byap.dev/#sec=guide).

| Bagian | Isinya | Lompat ke |
|---|---|---|
| Captions | 31 gaya teks bergerak | [1](#1-captions-teks-bergerak) |
| Animations | 279 adegan | [2](#2-animations-adegan-siap-isi) |
| Themes | 33 tema | [3](#3-themes-satu-gaya-untuk-semua-video) |
| Backgrounds | 10 latar | [4](#4-backgrounds-latar) |
| Assets | 100 gambar | [5](#5-assets-gambar-tempelan) |
| Sound effects | 43 efek suara | [6](#6-sound-effects-efek-suara) |
| Music | 46 musik | [7](#7-music-musik-tanpa-vokal) |
| Starters | 4 film utuh | [8](#8-starters-film-utuh) |
| Skills | 26 kemampuan tambahan | [9](#9-skills-kemampuan-tambahan) |
| Guide | Cara membuat video enak ditonton | [10](#10-guide-supaya-enak-ditonton) |

## Sebelum mulai

- Selesaikan [Siap-siap](0-siap-siap.md), lalu buka folder `toko-contoh` di OpenCode.
- Butuh uv, Node.js, dan FFmpeg. Belum ada? Tempel ini:

```text
Cek apakah uv, Node.js, dan FFmpeg sudah terpasang di komputerku. Yang belum ada, pandu aku memasangnya satu per satu.
```

- Buka galerinya: klik dua kali `ai-video-library/index.html`. Arahkan kursor ke kartu untuk melihat gerakannya, klik untuk membukanya.
- Tiap barang di galeri punya judul. Cukup salin judulnya ke prompt, AI yang mencari kodenya.

Semua prompt di bawah ditempel di OpenCode. Ganti nama file dan tulisannya dengan punyamu.

## 1. Captions: teks bergerak

![Lima gaya teks di atas video jaket](../gambar/teks.jpg)

Tulisan yang bergerak di atas videomu, misalnya nama barang atau satu kalimat penting. Ini bukan subtitle otomatis. Untuk subtitle dari suara, pakai [Edit video mentah](2-edit-video.md).

```text
Tempelkan gaya teks cap-lime-mint-pill di atas bahan/jaket.mp4, mulai detik 2, pakai gaya.py.
Tulisannya: "Baru masuk, cuma ada satu."
Ganti semua tulisan contohnya, sisanya jangan diubah.
```

Benar kalau: Ada `jaket-teks.mp4` di folder hasil, dan tidak ada tulisan Inggris yang tertinggal.

Yang menempel bersih waktu kami coba: `cap-lime-mint-pill`, `cap-paper-cutout`, `cap-sliced-word`, dan `cap-cobalt-slide-stack`. Yang membawa latar sendiri sehingga menutupi video: `cap-crimson-word-box`, `cap-documentary-two-font`, `cap-footage-letters`, `cap-marigold-mixed-lockup`, dan `cap-romance-ink-strip`. Sisanya ada yang menambah bayangan gelap, dan sembilan gaya belum kami coba.

## 2. Animations: adegan siap isi

Potongan 2 sampai 6 detik: pembuka, barang, perbandingan, angka, penutup. Beberapa adegan digabung jadi satu video.

Cara termudah sudah ada di [Video bergaya](7-video-bergaya.md). Mau memilih sendiri adegannya:

```text
Bikin video dari tiga adegan ini, pakai gaya.py:
1. anim-sw-slam-hook, tulisannya "Baru masuk."
2. anim-cc-vertical-whip-diamond, foto bahan/foto/IMG_2102.jpg, tulisannya "cuma ada satu"
3. anim-crg-spotlight-kinetic-cta, ajakannya "Kirim DM"
Musik mus-chillhop-bed. Simpan ke hasil/tiga-adegan.mp4.
Semua tulisan contoh wajib diganti. Pakai kata yang pendek.
```

Benar kalau: Videonya terdiri dari tiga adegan, dan fotomu muncul di adegan kedua.

Di galeri, saring dengan tugasnya: **Hooks** untuk pembuka, **Objects and ideas** untuk barang, **Comparisons** untuk membandingkan, **Endings** untuk penutup. Pilih yang tegak (9:16) untuk Reels dan TikTok.

## 3. Themes: satu gaya untuk semua video

Tema adalah paket warna, huruf, dan gerakan. Pakai satu tema terus, supaya orang mengenali videomu.

```text
Aku mau video tokoku pakai tema Whiteboard dari ai-video-library.
Cari adegan dari tema itu dengan gaya.py cari, pilih tiga yang cocok untuk jualan baju: pembuka, isi, penutup.
Tunjukkan pilihanmu dulu dan tulisan yang akan dipakai. Tunggu aku oke, baru buat videonya.
```

Benar kalau: AI menunjukkan tiga adegan dan menunggu jawabanmu.

Tema yang mudah dipakai tanpa orang bicara: Swiss Type, Cobalt Grid, Whiteboard, Cartoon, Stickman, dan Blueprint. Tema dengan orang bicara butuh rekaman wajahmu.

Empat tema lain (Living Atlas, Bright Science, Screenlife, Evidence Board) masih "coming soon". Filmnya bisa dilihat di [video.byap.dev](https://video.byap.dev/), tapi belum bisa dipakai.

## 4. Backgrounds: latar

![Satu jaket di sepuluh latar](../gambar/latar.jpg)

Latar polos untuk ditaruhi foto barang dan tulisan.

```text
Taruh foto bahan/foto/IMG_2101.jpg di latar bg-studio-radial-vignette, pakai gaya.py latar.
Judulnya "Jaket denim". Simpan ke hasil/latar.mp4.
```

Benar kalau: Jaketmu tampil di tengah latar, dan judulnya terbaca.

Sepuluh kodenya: `bg-studio-radial-vignette`, `bg-studio-vignette-spotlight`, `bg-editorial-warm-grid`, `bg-ember-sunlit-grid`, `bg-dusk-skyline`, `bg-halftone-sunburst`, `bg-lime-signal-halftone`, `bg-navy-cutting-mat`, `bg-obsidian-mosaic`, dan `bg-redline-sunlit-desk`.

## 5. Assets: gambar tempelan

Orang kartun, tangan menunjuk, bola dunia, dan 84 foto bulat. Cocok untuk hiasan, jangan dipakai sebagai foto barangmu.

```text
Cari gambar tangan menunjuk di ai-video-library dengan gaya.py cari --di assets.
Tempelkan di adegan promo-1 yang sudah kita buat, menunjuk ke jaketnya. Jangan menutupi tulisan. Lalu buat ulang videonya.
```

Benar kalau: Tangannya muncul dan tidak menutupi barang.

Foto bulat ada yang dari NASA dan pembuat lain. Sumber dan izinnya tertulis di `ai-video-library/assets/round-photos/manifest.json`.

## 6. Sound effects: efek suara

Suara pendek saat ada yang bergerak. Dengarkan dulu di galeri, lalu catat kodenya.

```text
Tambahkan efek suara ke hasil/video-bergaya.mp4 pakai gaya.py:
sfx-whoosh di detik 2.6, sfx-pop di detik 5.6, sfx-ding di detik 8.6.
```

Benar kalau: Ada `video-bergaya-efek.mp4`. Video aslinya tidak berubah.

| Kejadian | Pakai |
|---|---|
| Pindah adegan | `sfx-whoosh`, `sfx-swipe` |
| Tulisan muncul | `sfx-pop`, `sfx-tick` |
| Barang jatuh atau berhenti | `sfx-hit` |
| Memotret | `sfx-camera-flash`, `sfx-shutter` |
| Kertas atau label | `sfx-paper-slide`, `sfx-tape-rip` |
| Penutup | `sfx-ding`, `sfx-chime-up` |

Satu suara untuk satu gerakan. Kalau semua bersuara, tidak ada yang terasa.

## 7. Music: musik tanpa vokal

46 musik buatan AI. Dengarkan di galeri, bagian Music.

| Suasana | Coba |
|---|---|
| Santai, ngobrol | `mus-chillhop-bed`, `mus-jazzhop-lofi`, `mus-warm-light-guitar-beat` |
| Ceria, barang baru | `mus-upbeat-pop-drive`, `mus-funk-pop-slap-bass`, `mus-afro-pop-plucks` |
| Ramai, promo | `mus-warm-nu-disco-house`, `mus-upbeat-brass-house` |
| Gaya jalanan | `mus-hype-hop-piano`, `mus-dark-electro-fashion` |
| Cerita toko | `mus-founder-story-bed`, `mus-neo-soul-groove` |

```text
Buat ulang hasil/video-bergaya.mp4 dengan adegan yang sama, tapi musiknya mus-funk-pop-slap-bass.
```

Benar kalau: Gambarnya sama, musiknya berganti.

Untuk video yang ada orang bicara, kode musiknya dipakai di [Edit video mentah](2-edit-video.md).

## 8. Starters: film utuh

![Sembilan adegan dari film potongan kertas](../gambar/film.jpg)

Video 28 sampai 38 detik yang sudah lengkap dengan adegan, musik, dan efek suara. Bentuknya melebar (16:9), untuk YouTube atau situs, bukan Reels.

| Kode | Gayanya |
|---|---|
| `starter-cut-paper-16x9` | Potongan kertas berwarna |
| `starter-saas-launch-16x9` | Peluncuran produk, bersih dan modern |
| `starter-transfusion-16x9` | 3D merah gelap |
| `starter-vox-explainer-16x9` | Kolase koran, untuk menjelaskan sesuatu |

```text
Aku mau pakai starter-saas-launch-16x9 untuk tokoku. Jalankan: uv run gaya.py film starter-saas-launch-16x9
Lihat blok CONFIG-nya, lalu tanyakan info yang kamu butuhkan dariku.
Semua nama, kutipan, dan angka contoh wajib diganti. Kalau aku tidak punya kutipan pembeli atau angka, ganti dengan fakta sederhana tentang toko. Jangan mengarang.
Setelah aku jawab, buat videonya dengan --jadi di belakang perintah tadi.
```

Benar kalau: AI bertanya dulu, bukan langsung mengisi sendiri.

## 9. Skills: kemampuan tambahan

Skill mengajari AI satu keahlian baru. Skill tidak ikut di folder ini, jadi dipasang dari pembuatnya. Pasang satu saja sesuai kebutuhan.

Buatan Aaryan6, dari [Aaryan6/skills](https://github.com/Aaryan6/skills):

| Skill | Jadinya |
|---|---|
| `stickman` | Film orang-orangan garis, untuk cerita lucu atau tips |
| `whiteboard` | Tangan menggambar di papan tulis sambil ada suara |
| `stop-motion-explainer` | Video penjelasan bergaya kertas |
| `cinema-cut` | Rekaman bicara jadi potongan cepat ala film |
| `mannequin-3d` | Manekin 3D untuk gerakan olahraga |
| `gemini-tts` | Naskah jadi suara. Butuh key Gemini |
| `codex-image` | Membuat gambar. Butuh akun ChatGPT |
| `omni-flow` | Klip video AI. Butuh akun Google Flow |

```text
Pasang skill stickman untuk OpenCode di folder ini:
npx -y skills add Aaryan6/skills --skill stickman -a opencode -y
Setelah selesai, suruh aku membuka ulang OpenCode.
```

Buka ulang OpenCode, lalu minta videonya:

```text
Pakai skill stickman. Bikin video tegak 15 detik: orang bingung memilih jaket di depan lemari penuh, lalu menemukan satu yang pas. Tulisannya bahasa Indonesia.
```

18 skill lain dari pembuat berbeda ada di [halaman Skills](https://video.byap.dev/#sec=skills), lengkap dengan prompt pemasangannya. Skill berjalan dengan izin penuh di komputermu, jadi pasang hanya dari pembuat yang kamu percaya.

Membuat film dari nol lewat skill memakai token jauh lebih banyak daripada mengisi adegan yang sudah ada.

## 10. Guide: supaya enak ditonton

Ringkasan dari [tips desain](../toko-contoh/ai-video-library/skill/DESIGN-TIPS.md) di galeri itu.

**Sebelum membuat, cek tiap adegan**

1. Ada satu hal saja yang harus dilihat.
2. Bisa dimengerti tanpa suara, dalam satu detik.
3. Sudah ada yang bergerak sejak gambar pertama.
4. Tampilannya beda dari adegan sebelumnya.

**Tulisan.** Tiga sampai lima kata sekali tampil. Satu kata paling besar, sisanya kecil. Paling banyak dua jenis huruf.

**Letak.** Jangan taruh hal penting di bagian paling bawah atau di kanan bawah, karena tertutup tombol aplikasi. Sisakan ruang kosong sekitar sepertiga layar.

**Warna.** Satu warna latar, satu warna tulisan, satu warna penanda. Pakai yang sama di semua adegan.

**Dua detik pertama.** Mulai dari gambar paling menarik. Bukan logo, bukan "halo kak".

**Suara.** Efek suara pelan saja. Musik jangan mengalahkan orang bicara.

Minta AI memeriksa videomu dengan prompt ini:

```text
Baca ai-video-library/skill/DESIGN-TIPS.md. Lalu periksa tulisan di semua CONFIG video terakhirku.
Sebutkan paling banyak tiga hal yang perlu diperbaiki, mulai dari yang paling penting. Jangan mengubah apa pun dulu.
```

## Mau versi terbaru?

Galeri aslinya terus ditambah. Yang ada di sini salinan per 31 Desember 2026. Isi terbaru selalu ada di repo aslinya: [github.com/Aaryan6/ai-video-library](https://github.com/Aaryan6/ai-video-library).

Mengambil satu barang terbaru langsung dari sumbernya:

```text
Jalankan: npx -y ai-video-library add <kode> ./hasil/baru
Lalu tunjukkan blok CONFIG-nya.
```

Kalau galerinya membantumu, beri bintang di repo Aaryan6.
