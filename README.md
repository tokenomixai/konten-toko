# Konten Toko

Foto dan video jualan dari bahan seadanya, dikerjakan AI di laptopmu. Dibuat untuk pemilik toko baju yang belum pernah pakai AI.

**[Unduh ZIP](https://github.com/tokenomixai/konten-toko/archive/refs/heads/main.zip)** · [Panduan bergambar](https://tokenomixai.com/panduan/toko)

![Foto barang sebelum dan sesudah jadi foto katalog](gambar/sebelum-sesudah.jpg)

Barangnya tetap foto aslimu. Yang diganti cuma latarnya.

## Mulai dari sini

1. Unduh ZIP di atas, lalu klik dua kali untuk membukanya.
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
| [Rekap nota](prompt/5-nota.md) | 1 tabel yang bisa dibuka di Excel |
| [Agent sendiri](prompt/6-agent.md) | Taruh bahan, ketik `/konten`, tinggal cek |

Baru pertama kali? Mulai dari Foto katalog. Hasilnya dipakai lagi di caption dan video.

![Lima foto katalog dengan latar yang sama](gambar/katalog.jpg)

![Video mentah yang sudah diberi judul, subtitle, dan gambar selingan](gambar/edit-video.jpg)

![Video katalog dari lima foto](gambar/video-katalog.gif)

File utuhnya ada di [contoh-hasil](contoh-hasil).

## Isi folder toko-contoh

| File | Gunanya |
|---|---|
| `toko.txt` | Info tokomu. Dibaca AI sebelum mengerjakan apa pun |
| `bahan/` | Foto, video, dan nota mentah. Ada 5 foto untuk latihan, hapus kalau sudah tidak perlu |
| `hasil/` | Semua yang sudah jadi |
| `AGENTS.md` | Aturan kerja untuk AI. Boleh kamu tambah |
| `katalog.py`, `edit-video.py`, `video-katalog.py` | Alatnya. Tidak perlu dibuka |

Perintah `/konten` sudah terpasang di folder ini. Pasang dulu alat foto dan videonya lewat langkah pertama [Foto katalog](prompt/1-foto-katalog.md) dan [Edit video mentah](prompt/2-edit-video.md).

## Yang perlu kamu tahu

- Butuh laptop atau PC. Dari HP saja belum bisa.
- Sudah dicoba di Mac. Windows belum dicoba. Kalau kamu mencobanya dan macet, [ceritakan di sini](https://github.com/tokenomixai/konten-toko/issues).
- Mengganti latar, memotong video, dan membuat subtitle dikerjakan di komputermu. Pesan dan teks yang dibaca AI dikirim ke layanan AI. Foto nota juga, karena AI harus membacanya.
- Subtitle bisa salah dengar. Baca ulang sebelum diunggah.
- Belum bisa mengunggah otomatis ke Instagram atau TikTok.
- Jangan simpan key di folder ini, dan jangan kirim key ke siapa pun.

## Lisensi

[MIT](LICENSE). Foto contoh dan alat yang dipakai ada di [CREDITS](CREDITS.md).
