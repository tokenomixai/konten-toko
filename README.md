# Konten Toko

Foto dan video jualan dari bahan seadanya, dikerjakan AI di laptopmu. Dibuat untuk pemilik toko baju yang belum pernah pakai AI.

Satu paket dengan **[AI Video Library](https://github.com/Aaryan6/ai-video-library)** karya Aaryan6: 31 gaya teks, 279 animasi, 33 tema, 10 latar, 100 gambar, 43 efek suara, 46 musik, dan 26 skill. Galerinya sudah ada di dalam, tutorialnya bahasa Indonesia.

**[Unduh ZIP](https://github.com/tokenomixai/konten-toko/archive/refs/heads/main.zip)** · [Tutorial galeri lengkap](prompt/8-galeri-lengkap.md) · [Panduan bergambar](https://tokenomixai.com/panduan/toko) · [Repo galeri asli](https://github.com/Aaryan6/ai-video-library) · [Lihat galeri online](https://video.byap.dev/)

![Delapan belas contoh gaya dari galeri](gambar/galeri.jpg)

## Dari dua foto jadi video ini

![Video bergaya: pembuka, dua jaket, dan penutup](gambar/video-bergaya.gif)

Bahannya dua foto jaket biasa. AI memotong latarnya, memasukkannya ke adegan, mengganti tulisannya, lalu memasang musik. Suara naratornya kami tambahkan terpisah. [Tonton dengan suara](contoh-hasil/video-bergaya.mp4) atau [bikin punyamu](prompt/7-video-bergaya.md).

## Mulai dari sini

1. Unduh ZIP di atas, lalu klik dua kali untuk membukanya. Ukurannya sekitar 220 MB karena galerinya ikut di dalam.
2. Pindahkan folder `toko-contoh` ke Desktop.
3. Ikuti [Siap-siap](prompt/0-siap-siap.md) untuk memasang OpenCode, aplikasi tempat kamu ngobrol dengan AI.
4. Buka folder `toko-contoh` di OpenCode, lalu ganti isi `toko.txt` dengan tokomu.

## Mau bikin apa?

| Pilih | Jadinya |
|---|---|
| [Foto katalog](prompt/1-foto-katalog.md) | Foto asal jepret jadi seragam, semua barang sekaligus |
| [Edit video mentah](prompt/2-edit-video.md) | Salah ucap dibuang, hook di depan, ada subtitle dan musik |
| [Caption seminggu](prompt/3-caption.md) | 7 caption, satu barang satu hari |
| [Video katalog](prompt/4-promo.md) | 1 video dari foto katalog, tanpa rekam apa pun |
| [Video bergaya](prompt/7-video-bergaya.md) | 1 video dengan animasi dan musik dari galeri |
| [Rekap nota](prompt/5-nota.md) | 1 tabel yang bisa dibuka di Excel |
| [Agent sendiri](prompt/6-agent.md) | Taruh bahan, ketik `/konten`, tinggal cek |

Baru pertama kali? Mulai dari Foto katalog. Hasilnya dipakai lagi di caption dan video.

![Foto barang sebelum dan sesudah jadi foto katalog](gambar/sebelum-sesudah.jpg)

Barangnya tetap foto aslimu. Yang diganti cuma latarnya.

![Lima foto katalog dengan latar yang sama](gambar/katalog.jpg)

![Video mentah yang sudah diberi judul, subtitle, dan gambar selingan](gambar/edit-video.jpg)

![Video katalog dari lima foto](gambar/video-katalog.gif)

File utuhnya ada di [contoh-hasil](contoh-hasil). Di contoh video, suara naratornya dibuat dengan ElevenLabs.

## Isi galerinya

Buka `toko-contoh/ai-video-library/index.html` dengan klik dua kali. Semua bisa dilihat dan didengar dulu, tanpa internet. Klik nama bagian untuk tutorialnya.

| Bagian | Jumlah | Gunanya |
|---|---|---|
| [Animations](prompt/8-galeri-lengkap.md#2-animations-adegan-siap-isi) | 279 | Adegan siap isi: pembuka, foto barang, perbandingan, angka, penutup. 239 tegak untuk Reels, sisanya melebar |
| [Captions](prompt/8-galeri-lengkap.md#1-captions-teks-bergerak) | 31 | Gaya teks bergerak |
| [Themes](prompt/8-galeri-lengkap.md#3-themes-satu-gaya-untuk-semua-video) | 33 | Satu paket warna, huruf, dan gerakan |
| [Backgrounds](prompt/8-galeri-lengkap.md#4-backgrounds-latar) | 10 | Latar bergerak |
| [Assets](prompt/8-galeri-lengkap.md#5-assets-gambar-tempelan) | 100 | Gambar tanpa latar dan foto |
| [Sound effects](prompt/8-galeri-lengkap.md#6-sound-effects-efek-suara) | 43 | Efek suara |
| [Music](prompt/8-galeri-lengkap.md#7-music-musik-tanpa-vokal) | 46 | Musik tanpa vokal, buatan AI |
| [Starters](prompt/8-galeri-lengkap.md#8-starters-film-utuh) | 4 | Video utuh yang tinggal diganti isinya |
| [Skills](prompt/8-galeri-lengkap.md#9-skills-kemampuan-tambahan) | 26 | Kemampuan tambahan untuk AI, dipasang dari pembuatnya |
| [Guide](prompt/8-galeri-lengkap.md#10-guide-supaya-enak-ditonton) | | Cara membuat video yang enak ditonton |

Galerinya karya [Aaryan6](https://github.com/Aaryan6/ai-video-library), disalin ke sini dengan lisensi MIT. Yang baru dari kami: `gaya.py`, supaya AI bisa langsung mengambil adegan, memotong foto barang, dan menggabungkannya jadi satu video.

Sudah kami coba untuk jualan: `anim-sw-slam-hook`, `anim-cg-object-disc`, `anim-cc-vertical-whip-diamond`, dan `anim-crg-spotlight-kinetic-cta`. Yang lain belum kami coba satu per satu.

## Isi folder toko-contoh

| File | Gunanya |
|---|---|
| `toko.txt` | Info tokomu. Dibaca AI sebelum mengerjakan apa pun |
| `bahan/` | Foto, video, dan nota mentah. Ada 5 foto untuk latihan, hapus kalau sudah tidak perlu |
| `hasil/` | Semua yang sudah jadi |
| `AGENTS.md` | Aturan kerja untuk AI. Boleh kamu tambah |
| `ai-video-library/` | Galeri animasi, tema, dan musik |
| `katalog.py`, `edit-video.py`, `video-katalog.py`, `gaya.py` | Alatnya. Tidak perlu dibuka |

Perintah `/konten` sudah terpasang di folder ini. Pasang dulu alat foto dan videonya lewat langkah pertama [Foto katalog](prompt/1-foto-katalog.md) dan [Edit video mentah](prompt/2-edit-video.md).

## Yang perlu kamu tahu

- Butuh laptop atau PC. Dari HP saja belum bisa.
- Sudah dicoba di Mac. Windows belum dicoba. Kalau kamu mencobanya dan macet, [ceritakan di sini](https://github.com/tokenomixai/konten-toko/issues).
- Mengganti latar, memotong video, dan membuat subtitle dikerjakan di komputermu. Pesan dan teks yang dibaca AI dikirim ke layanan AI. Foto nota juga, karena AI harus membacanya.
- Subtitle bisa salah dengar. Baca ulang sebelum diunggah.
- Belum bisa mengunggah otomatis ke Instagram atau TikTok.
- Jangan simpan key di folder ini, dan jangan kirim key ke siapa pun.

## Lisensi

[MIT](LICENSE). Folder `ai-video-library` punya [lisensinya sendiri](toko-contoh/ai-video-library/LICENSE), juga MIT. Foto contoh dan alat yang dipakai ada di [CREDITS](CREDITS.md).
