# Rekap nota dan pesanan

1 tabel yang bisa dibuka di Excel.

## Siapkan ini

- Foto nota belanja, atau salinan chat pesanan
- Nota dengan data pribadi disisihkan dulu

## 1. Kumpulkan notanya

Bikin folder `nota` di dalam `bahan`, lalu masukkan foto notanya. Pesanan dari chat? Salin teksnya ke satu file. Isi nota ikut dikirim ke AI, jadi sisihkan yang memuat nomor rekening atau alamat orang.

Benar kalau: Semua nota ada di folder bahan/nota.

## 2. Pilih model yang bisa lihat gambar

Nggak semua AI bisa membaca foto. Ketik `/models` di OpenCode, lalu pilih model yang bertanda vision di [daftar model](https://tokenomixai.com/#models).

Benar kalau: Nama modelnya berganti di bawah kotak chat.

## 3. Isi, salin, tempel

Coba dulu dengan 5 nota. Kalau sudah benar, baru masukkan semuanya.

Ganti bagian ini dengan punyamu:

- Bulan yang direkap: `Januari 2027`

```text
Rekap semua nota di folder bahan/nota untuk Januari 2027.
Kalau kamu tidak bisa melihat gambar, berhenti sekarang dan suruh aku ganti model lewat /models. Jangan pakai OCR atau membuat program.

1. Baca tiap foto atau file. Ambil tanggal, nama toko atau pembeli, barang, jumlah, dan total.
2. Pakai tanggal yang tertulis di nota, bukan tanggal file.
3. Simpan ke hasil/rekap.csv dengan pemisah titik koma, supaya rapi di Excel. Satu baris satu barang, ditambah kolom nama file notanya.
4. Yang buram atau tidak terbaca jangan ditebak. Tulis CEK di kolomnya.
5. Terakhir, sebutkan jumlah nota, jumlah yang perlu dicek, dan total per minggu.

Jangan ubah, pindahkan, atau hapus file aslinya.
```

Benar kalau: Ada rekap.csv di folder hasil.

## 4. Cocokkan dengan kertasnya

AI bisa salah baca angka. Cek semua baris bertanda CEK, lalu ambil 5 nota acak dan bandingkan totalnya.

Benar kalau: Lima nota itu cocok semua.

## Kalau macet

- **AI menyuruh ganti model.** Modelnya belum bisa melihat gambar. Ulangi langkah 2, lalu mulai chat baru.
- **Di Excel semuanya numpuk di satu kolom.** Bilang: "ganti pemisahnya jadi koma". Tiap Excel bisa beda.

Lanjut: [Agent sendiri](6-agent.md)
