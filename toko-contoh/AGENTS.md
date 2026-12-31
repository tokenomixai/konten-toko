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

Folder `ai-video-library` berisi ratusan adegan, teks bergerak, musik, dan suara siap pakai. Jangan membaca isi folder itu dan jangan membuka `gaya.py`. Cukup jalankan perintahnya. Kalau perintahnya berhasil, langsung laporkan. Jangan memeriksa ulang gambar, huruf, atau ukurannya, karena aku yang menonton.

**Kalau aku tidak menyebut gaya tertentu**, satu perintah ini sudah mengerjakan semuanya: memotong latar foto, mengisi adegan, dan memasang musik.

`uv run gaya.py promo --pembuka "Baru masuk." --barang "IMG_2101.jpg=Jaket denim, biru muda" --barang "IMG_2102.jpg=Jaket kerja, biru tua" --penutup "Mau? DM aja." --warna "#0a6cf0" --musik mus-chillhop-bed --keluar hasil/video-bergaya.mp4`

- Foto diambil dari `bahan/foto`. Format barang: `file=nama, keterangan`. Nama paling panjang 14 huruf.
- Pembuka dan penutup dua atau tiga kata pendek.
- Kalau jenis atau warna barangnya tidak kusebut, tanya aku. Jangan menebak dari foto.

**Kalau aku memilih gaya dari galeri:**

1. Cari kodenya: `uv run gaya.py cari "<judul atau kata Inggris>" --di animations`. Pilih yang `9:16` dan `full`.
2. `uv run gaya.py potong bahan/foto/<file>`, lalu `uv run gaya.py ambil <kode> --nama <nama>` untuk tiap adegan.
3. Salin foto dari `hasil/potong` ke `hasil/gaya/<nama>/foto`. Ubah **hanya** blok `CONFIG` di `hasil/gaya/<nama>/index.html`. Semua tulisan, nama, dan angka contoh wajib diganti, sependek contohnya.
4. `uv run gaya.py jadi <nama> <nama> --musik <kode mus-...> --keluar hasil/<judul>.mp4`.

**Perintah lain di `gaya.py`:**

- `uv run gaya.py tempel <nama> <video> --mulai <detik>`: menempelkan gaya teks (`cap-...`, sudah di-`ambil` dan CONFIG-nya diisi) di atas video. Hasilnya `hasil/<video>-teks.mp4`.
- `uv run gaya.py efek <video> <kode sfx>@<detik> ...`: memasang efek suara. Hasilnya `hasil/<video>-efek.mp4`.
- `uv run gaya.py film <kode starter-...>`: menyalin film utuh. Isi CONFIG-nya, lalu jalankan lagi dengan `--jadi`.
- `uv run gaya.py latar <kode bg-...> bahan/foto/<file> --judul "Jaket denim" --keluar hasil/latar.mp4`: foto barang di atas latar bergaya. Sekali jalan, tidak perlu `potong` atau `ambil` dulu.
- Gambar tempelan (`asset-...`): `uv run ai-video-library/skill/scripts/lib.py use <kode> hasil/aset`.
