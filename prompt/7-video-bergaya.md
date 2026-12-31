# Video bergaya

Jalan pintas untuk isi galeri. Semua bagiannya dijelaskan di [Galeri lengkap](8-galeri-lengkap.md).

Pilih gaya dari galeri, foto barangmu yang masuk ke dalamnya.

![Video contoh: pembuka, dua jaket, dan penutup](../gambar/video-bergaya.gif)

## Siapkan ini

- Folder `toko-contoh` dari ZIP repo ini, karena galerinya ada di dalamnya
- 2 sampai 5 foto barang di `bahan/foto`
- uv, Node.js, dan FFmpeg. Sudah terpasang kalau kamu pernah menyelesaikan [Edit video mentah](2-edit-video.md)

## 1. Buka galerinya

Di folder `toko-contoh`, buka `ai-video-library`, lalu klik dua kali `index.html`. Galerinya terbuka di browser, tanpa internet pun bisa. Tulisannya bahasa Inggris, tapi kamu cukup melihat gerakannya.

Benar kalau: Ada deretan animasi yang bergerak.

## 2. Pilih yang kamu suka

Buka bagian **Animations** untuk adegan dan **Music** untuk musik. Pilih yang tegak, bukan yang melebar. Catat judulnya.

Bingung milih? Lewati saja. AI memakai pasangan yang sudah kami coba.

Benar kalau: Kamu punya satu atau dua judul, atau memutuskan ikut pilihan AI.

## 3. Isi, salin, tempel

Pertama kali jalan agak lama, karena mengunduh alat foto dan browser kecil.

Ganti bagian ini dengan punyamu:

- Barang 1: `IMG_2101.jpg = jaket denim, biru muda`
- Barang 2: `IMG_2102.jpg = jaket kerja, biru tua`
- Pembuka: `Baru masuk.`
- Penutup: `Mau? DM aja.`
- Gaya: `pilihan yang sudah teruji`, atau judul dari galeri
- Kode musik: `mus-chillhop-bed`

```text
Bikin video bergaya dari ai-video-library, ikuti AGENTS.md.

Barang di bahan/foto:
- IMG_2101.jpg = jaket denim, biru muda
- IMG_2102.jpg = jaket kerja, biru tua
Pembuka: Baru masuk.
Penutup: Mau? DM aja.
Gaya: pilihan yang sudah teruji
Musik: mus-chillhop-bed

Tulisan tiap barang cukup jenis dan warna yang kutulis di atas. Jangan mengarang harga, ukuran, atau kondisi.
Simpan ke hasil/video-bergaya.mp4, lalu berhenti.
```

Benar kalau: Ada video-bergaya.mp4 di folder hasil.

## 4. Tonton, lalu minta perubahan

Sebut bagian yang kurang pas.

```text
Warna pembuka dan penutupnya ganti hijau tua.
Tulisan jaket kedua kepanjangan, pendekkan.
```

Benar kalau: Nggak ada tulisan yang keluar layar atau tulisan contoh berbahasa Inggris yang tertinggal.

## Kalau macet

- **Ada tulisan yang bukan punyamu.** Itu tulisan contoh dari galeri. Bilang: "ganti semua tulisan contoh di CONFIG".
- **Nama barang ditolak.** Paling panjang 14 huruf supaya muat. Pendekkan, misalnya "Jaket denim".
- **Tulisannya keluar layar.** Kata yang panjang sering nggak muat. Bilang: "pakai kata yang lebih pendek".
- **Gayanya butuh video orang bicara.** Sebagian adegan memang dibuat untuk itu. Pilih yang lain, atau bilang: "cari yang tidak butuh pembicara".

Lanjut: [Galeri lengkap, bagian demi bagian](8-galeri-lengkap.md)
