# Agent sendiri

Taruh bahan, ketik /konten, tinggal cek.

## Siapkan ini

- Sudah pernah menyelesaikan Foto katalog dan Edit video mentah
- toko.txt yang gayanya sudah pas

## 1. Isi, salin, tempel

Kamu cuma menuliskan kebiasaan kerjamu supaya AI ingat. Nggak ada coding.

Ganti bagian ini dengan punyamu:

- Yang nggak boleh ditulis: `harga dan merek`

```text
Bikin agent untuk tokoku. Buat dua file ini, lalu berhenti. Jangan dijalankan dulu.

File AGENTS.md:
- Baca toko.txt sebelum mengerjakan apa pun.
- Bekerja hanya di folder ini.
- Alatnya: uv run katalog.py, uv run edit-video.py, dan uv run video-katalog.py. Semuanya sudah terpasang dan teruji. Langsung jalankan dengan uv run, jangan membaca atau memeriksanya dulu. Kalau gagal, tunjukkan pesannya.
- Aku bukan orang teknis. Jawab singkat, bahasa sehari-hari.
- Isi folder bahan tidak pernah diubah atau dihapus. Semua hasil masuk ke folder hasil.
- Jangan pernah menulis harga dan merek. Jangan mengarang stok, diskon, atau testimoni.
- Kekurangan barang selalu disebut jujur.
- Jangan minta, baca, atau tampilkan API key.

File .opencode/commands/konten.md, dengan description "Ubah bahan baru jadi konten siap unggah":
1. Cari foto baru di bahan/foto dan video baru di bahan yang belum ada hasilnya. Kalau tidak ada, bilang lalu berhenti.
2. Foto: beri kode SKU lanjutan di bahan/foto-sku, jalankan uv run katalog.py bahan/foto-sku hasil/katalog, tambahkan ke daftar.csv, lalu tanya nama, ukuran, dan kondisinya.
3. Video: jalankan uv run edit-video.py bahan/<file> untuk melihat kalimat bernomor, lalu tampilkan usulan yang dibuang, hook, penutup, dan b-roll dari bahan/b-roll. Tunggu aku oke, baru edit dengan edit-video.py.
4. Tulis satu caption untuk tiap barang dan tiap video, simpan di hasil/caption.txt.
5. Tutup dengan daftar pendek: apa yang jadi, di mana, dan apa yang perlu aku cek.
```

Benar kalau: AI bilang dua file itu sudah dibuat.

## 2. Buka ulang OpenCode

Tutup aplikasinya, buka lagi, lalu buka folder `toko`. Perintah baru terbaca setelah dibuka ulang.

Benar kalau: Ketik garis miring, muncul pilihan konten.

## 3. Kasih kerjaan pertama

Taruh 3 foto baru di `bahan/foto`, lalu ketik ini.

```text
/konten
```

Benar kalau: Agent-nya mulai sendiri dan bertanya kalau ada yang kurang.

## 4. Ajari dari kesalahannya

Tiap ada yang salah, jangan cuma diperbaiki. Minta dicatat, supaya besok nggak terulang.

```text
Caption-nya jangan pakai kata "bestie".
Catat aturan ini di AGENTS.md.
```

Benar kalau: Aturannya tertulis di AGENTS.md.

## Kalau macet

- **/konten nggak muncul.** Pastikan yang dibuka folder toko, bukan folder lain. Lalu buka ulang OpenCode.
- **Agent jalan terus tanpa nanya.** Bilang: "ubah konten.md, selalu tunggu persetujuanku sebelum mengedit video".
