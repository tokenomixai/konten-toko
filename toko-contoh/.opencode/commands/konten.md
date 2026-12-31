---
description: Ubah bahan baru jadi konten siap unggah
---

Kerjakan dengan aturan di AGENTS.md.

1. **Cari bahan baru.**
   - Foto baru: file di `bahan/foto` yang namanya belum ada di kolom `foto asli` pada `hasil/katalog/daftar.csv`. Kalau `daftar.csv` belum ada, semua foto dihitung baru.
   - Video baru: file video yang langsung ada di `bahan` dan belum punya `hasil/<nama>-jadi.mp4`.
   - Kalau tidak ada bahan baru, bilang lalu berhenti.

2. **Foto.** Beri kode SKU lanjutan, mulai dari `BRG-001` kalau belum ada. Salin fotonya ke `bahan/foto-sku/<KODE>.<ext>`, jangan dipindahkan. Jalankan `uv run katalog.py bahan/foto-sku hasil/katalog`. Tambahkan barisnya ke `hasil/katalog/daftar.csv` (`kode;foto asli;nama barang;ukuran;kondisi`), lalu tanya nama, ukuran, dan kondisi tiap barang. Isi kolomnya setelah aku jawab, apa adanya.

3. **Video.** Jalankan `uv run edit-video.py bahan/<file>` untuk melihat kalimat bernomor. Tampilkan usulan yang dibuang, hook, penutup, judul, b-roll dari `bahan/b-roll`, dan kata yang salah tulis. Tunggu aku oke, baru jalankan sekali:
   `uv run edit-video.py bahan/<file> --hook <nomor> --isi <nomor lain, termasuk penutup> --judul "<maksimal 5 kata>" --broll <nomor>=<file> --betulkan <salah>=<benar> --musik mus-chillhop-bed`

4. **Caption.** Tulis satu caption untuk tiap barang baru dan tiap video baru, dengan gaya di `toko.txt`. Tambahkan ke `hasil/caption.txt`, jangan hapus yang lama.

5. **Tutup** dengan daftar pendek: apa yang jadi, di mana, dan apa yang perlu aku cek.
