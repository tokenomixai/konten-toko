# Edit video mentah

Salah ucap dibuang, hook di depan, ada subtitle dan musik.

## Siapkan ini

- 1 video dari HP, kamu yang bicara, boleh banyak salahnya
- Panjangnya 30 detik sampai 3 menit
- 2 atau 3 video pendek barangnya dari dekat

## 1. Pasang alat videonya, sekali saja

Tempel di chat OpenCode. Unduhannya sekitar 300 MB.

```text
Pasang ffmpeg-skill di komputerku:
npx -y ffmpeg-skill setup --opencode
npx -y ffmpeg-skill setup speech
Pasang juga uv dari https://docs.astral.sh/uv, dan unduh https://tokenomixai.com/docs/toko/edit-video.py ke folder ini.
Kalau Node.js atau FFmpeg belum ada, pandu aku memasangnya.
Buat juga folder bahan/b-roll.
```

Benar kalau: AI bilang whisper small siap, dan ada edit-video.py di folder toko. Tutup dan buka lagi OpenCode.

## 2. Rekam, jangan takut salah

Salah ngomong? Jangan dimatikan. Diam sebentar, lalu ulangi kalimatnya dari awal. Pindahkan ke folder `bahan` lewat kabel atau Google Drive. Lewat WhatsApp biasa gambarnya jadi pecah.

Benar kalau: Videonya bisa diputar dari folder bahan.

## 3. Siapkan b-roll

B-roll itu gambar selingan waktu kamu bicara. Untuk barang yang kamu jual, rekam sendiri: bahan dari dekat, kancing, label ukuran, masing-masing 5 detik. Untuk suasana, ambil gratis di [Pexels](https://www.pexels.com/videos/) atau [Pixabay](https://pixabay.com/videos/). Jangan pakai video orang lain seolah itu barangmu.

Benar kalau: Ada 2 atau 3 klip di folder bahan/b-roll.

## 4. Pilih musik

Dengarkan di [video.byap.dev](https://video.byap.dev/), bagian Music. Isinya 46 musik tanpa vokal buatan AI, gratis. Belum mau milih? Pakai `mus-chillhop-bed` yang santai, atau `mus-warm-nu-disco-house` yang lebih ramai.

Benar kalau: Kamu punya satu kode yang diawali mus-.

## 5. Isi, salin, tempel

AI nggak langsung memotong. Dia menunjukkan rencananya dulu.

Ganti bagian ini dengan punyamu:

- Nama file videonya: `jaket.mp4`
- Mau penonton ngapain?: `DM Instagram`
- Kode musik: `mus-chillhop-bed`

```text
Edit video bahan/jaket.mp4 jadi video vertikal untuk Reels, pakai edit-video.py. Video asli jangan diubah.

TAHAP 1, tampilkan rencananya dulu:
- Jalankan: uv run edit-video.py bahan/jaket.mp4
  Muncul semua kalimat bernomor. Tunjukkan semuanya ke aku.
- Tandai yang dibuang: salah ucap, kalimat yang diulang, sapaan, dan obrolan di luar topik. Kalau diulang, pakai yang terakhir.
- Pilih hook: satu kalimat paling bikin penasaran, untuk ditaruh di depan.
- Pilih penutup: kalimat yang mengajak DM Instagram. Kalau tidak ada, bilang, jangan dikarang.
- Usulkan di kalimat mana tiap video dari bahan/b-roll muncul, dan kata mana yang salah tulis.
Tunggu aku bilang oke.

TAHAP 2, setelah aku oke, jalankan sekali:
uv run edit-video.py bahan/jaket.mp4 --hook <nomor> --isi <nomor lain, termasuk penutup> --judul "<maksimal 5 kata>" --broll <nomor>=<file> --betulkan <salah>=<benar> --musik mus-chillhop-bed
Lalu tulis satu caption di sebelah videonya, dan berhenti. Jangan mengedit pakai cara lain. Kalau gagal, tunjukkan pesannya.
```

Benar kalau: Muncul daftar kalimat bernomor dan usulan mana yang dibuang.

## 6. Setujui rencananya

Cek apakah kalimat penting ikut dibuang, dan apakah tulisannya benar. Waktu kami coba, "kancingnya" pernah ditulis "kencingnya".

```text
Nomor 4 jangan dibuang. Hook-nya pakai nomor 6.
"kencingnya" harusnya "kancingnya". Sisanya oke, lanjut.
```

Benar kalau: AI mulai membuat videonya.

## 7. Tonton, lalu unggah

Buka folder `hasil`. Kurang pas? Minta saja: "musiknya kekecilan", "b-roll-nya lebih lama". Kalau sudah oke, unggah sendiri ke Instagram atau TikTok.

Benar kalau: Kamu sudah nonton sampai habis, pakai suara.

## Kalau macet

- **Kalimat yang benar ikut hilang.** Sebut nomornya: "nomor 5 masukkan lagi".
- **Penutupnya hilang.** Bilang: "nomor penutupnya belum masuk ke --isi". Kalimat yang nomornya nggak disebut memang dibuang.
- **Subtitle tidak muncul.** Videonya sudah punya tulisan sebelumnya. Pakai video asli dari HP, bukan yang sudah diedit.
- **Wajahnya terpotong.** Bilang: "geser fokusnya ke kiri" atau "ke kanan".

Lanjut: [Caption seminggu](3-caption.md)
