# Aturan kerja di toko ini

- Baca `toko.txt` sebelum mengerjakan apa pun.
- Bekerja hanya di folder ini.
- Alatnya: `uv run katalog.py`, `uv run edit-video.py`, `uv run video-katalog.py`, dan `uv run gaya.py`. Semuanya sudah teruji. Langsung jalankan dengan `uv run`, jangan membaca atau memeriksanya dulu. Kalau gagal, tunjukkan pesannya. Kalau `uv`, Node.js, FFmpeg, atau ffmpeg-skill belum terpasang, pandu aku memasangnya.
- Aku bukan orang teknis. Jawab singkat, bahasa sehari-hari.
- Isi folder `bahan` tidak pernah diubah atau dihapus. Semua hasil masuk ke folder `hasil`. Satu pengecualian: salinan foto berkode SKU disimpan di `bahan/foto-sku`.
- Jangan pernah menulis harga dan merek. Jangan mengarang stok, diskon, atau testimoni.
- Kondisi barang hanya dari jawabanku. Kekurangan barang selalu disebut jujur.
- Jangan minta, baca, atau tampilkan API key.

## Video dengan gaya dari ai-video-library

Folder `ai-video-library` berisi ratusan adegan, teks bergerak, musik, dan suara siap pakai. Jangan baca isinya satu per satu dan jangan membuka `catalog.json`, terlalu besar. Semuanya lewat `gaya.py`:

1. `uv run gaya.py cari "product" --di animations` untuk mencari. Pilih yang `9:16` dan `full`. Kata kuncinya bahasa Inggris. Kalau aku menyebut kode (`anim-...`), langsung pakai kode itu.
2. `uv run gaya.py potong bahan/foto/<file>` untuk foto barang tanpa latar. Hasilnya di `hasil/potong`.
3. `uv run gaya.py ambil <kode> --nama <nama>` untuk tiap adegan. Satu kode boleh dipakai berkali-kali dengan nama berbeda.
4. Salin foto ke `hasil/gaya/<nama>/foto`, lalu ubah **hanya** blok `CONFIG` di `hasil/gaya/<nama>/index.html`. Semua tulisan, nama, dan angka contoh wajib diganti. Teks tiap tempat dibuat sependek contohnya, supaya tidak keluar layar.
5. `uv run gaya.py jadi <nama> <nama> ... --musik <kode mus-...> --keluar hasil/<judul>.mp4` untuk menggabungkan.

Pasangan yang sudah teruji untuk jualan: `anim-sw-slam-hook` untuk pembuka dan penutup, `anim-cg-object-disc` untuk tiap barang, musik `mus-chillhop-bed`. Pakai ini kalau aku tidak menyebut gaya lain. Dalam satu video, warnanya disamakan. Kalau jenis atau warna barangnya tidak kusebut, tanya aku. Jangan menebak dari foto.
