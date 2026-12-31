# Foto katalog

Foto asal jepret jadi seragam, semua SKU sekaligus.

## Siapkan ini

- Foto barang dari HP, boleh di lantai atau di gantungan
- Satu foto satu barang, seluruh barangnya kelihatan
- Latar berantakan nggak masalah

## 1. Pasang alat fotonya, sekali saja

Tempel di chat OpenCode. AI yang memasangkan, kamu tinggal menyetujui saat ditanya.

```text
Pasang uv dari https://docs.astral.sh/uv di komputerku.
Lalu unduh https://tokenomixai.com/docs/toko/katalog.py ke folder ini.
Buat juga folder bahan/foto.
```

Benar kalau: Ada file katalog.py di folder toko.

## 2. Foto semua barangnya

Taruh di lantai, atau gantung di mana saja. Nggak usah mikirin latarnya. Cukup jaga tiga hal: seluruh barang masuk foto, tempatnya terang, dan warna barang beda dari warna lantai.

Benar kalau: Semua foto sudah ada di folder bahan/foto.

## 3. Isi, salin, tempel

Satu prompt ini untuk semua foto. Sepuluh atau seratus, langkahnya sama. Pertama kali jalan bisa 5 menit lebih, karena alatnya mengunduh ratusan MB dulu. Biarkan saja sampai selesai.

Ganti bagian ini dengan punyamu:

- Warna latar katalog: `krem muda`
- Kode SKU pertama: `JKT-001`

```text
Bikin foto katalog dari semua foto di folder bahan/foto.

1. Salin fotonya ke bahan/foto-sku. Beri nama kode SKU berurutan mulai dari JKT-001, urut nama file aslinya. Foto asli jangan diubah.
2. Jalankan: uv run katalog.py bahan/foto-sku hasil/katalog --latar "#......"
   Ganti titik-titiknya dengan kode warna untuk krem muda.
3. Buat hasil/katalog/daftar.csv dengan pemisah titik koma: kode, foto asli, nama barang, ukuran, kondisi. Tiga kolom terakhir kosongkan, aku yang isi.
4. Kalau ada baris CEK, sebutkan foto mana dan kenapa.

Jangan ubah bentuk atau warna barangnya.
```

Benar kalau: AI menyebut berapa foto yang jadi.

## 4. Cek sekali lihat

Buka `_lihat-semua.jpg` di folder `hasil/katalog`. Semua barang tampil berjajar kayak di Instagram. Ada yang jelek? Foto ulang yang itu saja, lalu tempel prompt-nya lagi.

Benar kalau: Nggak ada barang yang terpotong.

## 5. Lengkapi daftarnya

Buka `daftar.csv` di Excel, isi nama barang, ukuran, dan kondisi. Daftar ini dipakai lagi waktu bikin caption dan video.

Benar kalau: Tiap kode punya nama dan ukuran. Fotonya siap diunggah.

## Kalau macet

- **Lantainya ikut kebawa.** Biasanya di sela lengan atau di bawah jaket yang terbuka. Kancingkan bajunya, atau alasi kain polos.
- **Barangnya terpotong.** Mundur sedikit waktu memotret. Bagian yang di luar foto nggak bisa dimunculkan lagi.
- **Yang kepotong malah barang lain.** Singkirkan sepatu, tas, atau gantungan lain di dekatnya. Alatnya mengambil semua yang tampak seperti barang.
- **Ganti warna latar, tapi hasilnya tetap sama.** Foto yang sudah jadi memang dilewati supaya cepat. Bilang: "jalankan lagi pakai --ulang".
- **Laptopnya lambat.** Bilang: "pakai --model u2net". Lebih ringan, tapi pinggirannya sedikit kurang rapi.

Lanjut: [Caption seminggu](3-caption.md)
