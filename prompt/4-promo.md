# Video katalog

1 video dari foto katalog, tanpa rekam apa pun.

## Siapkan ini

- 5 foto dari jalur Foto katalog
- Nama dan satu keterangan pendek tiap barang

## 1. Siapkan fotonya

Selesaikan dulu [Foto katalog](1-foto-katalog.md). Alat videonya sama dengan [Edit video mentah](2-edit-video.md), jadi kalau belum, pasang dulu lewat langkah pertama di sana.

Benar kalau: Ada foto di hasil/katalog, dan daftar.csv sudah diisi.

## 2. Isi, salin, tempel

Pertama kali jalan agak lama, karena mengunduh browser kecil untuk membuat videonya.

Ganti bagian ini dengan punyamu:

- Tulisan penutup: `Mau? DM aja.`
- Kode musik: `mus-chillhop-bed`

```text
Bikin video katalog dari 5 barang pertama di hasil/katalog/daftar.csv.

1. Kalau video-katalog.py belum ada di folder ini, unduh dari https://tokenomixai.com/docs/toko/video-katalog.py
2. Jalankan: uv run video-katalog.py --penutup "Mau? DM aja."
3. Ambil musik: npx -y ai-video-library add mus-chillhop-bed ./musik
4. Pasang musiknya pakai ffmpeg-skill: edit hasil/video-katalog.mp4 --music <file mp3-nya> -o hasil/video-katalog-musik.mp4
5. Kalau ada baris CEK, sebutkan barang mana dan kenapa. Lalu berhenti.

Jangan menulis videonya dari nol. Jangan mengarang harga atau keterangan barang.
```

Benar kalau: Ada video-katalog-musik.mp4 di folder hasil.

## 3. Ganti gayanya

Mau warna atau huruf lain? Minta perubahan kecil kayak ini. Meniru gaya dari [video.byap.dev](https://video.byap.dev/) juga bisa, tapi tokennya jauh lebih banyak.

```text
Di video-katalog/index.html, ubah nama barang jadi merah tua dan sedikit lebih besar.
Cukup ubah bagian style. Lalu jalankan npx -y hyperframes render video-katalog -o hasil/video-katalog.mp4 dan pasang musiknya lagi.
```

Benar kalau: Tulisannya masih enak dibaca di layar HP.

## 4. Pakai lagi minggu depan

Barang baru masuk? Bilang: "bikin video katalog lagi, mulai dari JKT-006". Warna dan huruf yang sudah kamu ubah tetap dipakai.

Benar kalau: Video kedua jadi tanpa mengulang dari awal.

## Kalau macet

- **Muncul Unsupported engine.** Node.js-nya terlalu lama. Pasang versi terbaru dari nodejs.org, lalu buka ulang OpenCode.
- **Tulisannya ketutup tombol Instagram.** Bilang: "naikkan teksnya, jauhkan dari tepi kanan dan bawah".

Lanjut: [Agent sendiri](6-agent.md)
