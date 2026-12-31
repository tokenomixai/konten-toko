# Siap-siap, sekali saja

## 1. Bikin folder toko

**Windows**

Buka Desktop, klik kanan di tempat kosong, pilih **New**, lalu **Folder**. Beri nama `toko`.

**Mac**

Buka Desktop, klik kanan di tempat kosong, pilih **New Folder**. Beri nama `toko`.

Benar kalau: Ada folder bernama toko di Desktop.

## 2. Ambil key kamu

Key itu semacam kartu akses, supaya AI tahu ini kamu. Pilih [paket](https://tokenomixai.com/#pricing), bayar pakai QRIS, lalu salin key yang muncul. Jangan dikirim ke siapa pun.

Benar kalau: Kamu punya teks yang diawali sk-tkx-.

## 3. Tempel satu perintah

**Windows**

Klik Start, ketik **PowerShell**, tekan Enter. Layar biru atau hitam itu wajar. Tempel perintah ini, tekan Enter, lalu tempel key saat diminta.

```text
irm https://tokenomixai.com/install/opencode.ps1 | iex
```

**Mac**

Tekan **Command + Spasi**, ketik **Terminal**, tekan Enter. Tempel perintah ini, tekan Enter, lalu tempel key saat diminta.

```text
bash <(curl -fsSL https://tokenomixai.com/install/opencode.sh)
```

Benar kalau: Muncul tulisan Selesai. Jendelanya boleh ditutup.

## 4. Pasang OpenCode

Ini aplikasi tempat kamu ngobrol dengan AI. Unduh di [opencode.ai/download](https://opencode.ai/download), pasang, lalu buka. Pilih **Open folder** dan arahkan ke folder `toko`.

Benar kalau: Nama folder toko tampil di aplikasinya.

## 5. Kenalkan tokomu

Tempel ini di kotak chat, ganti isinya dengan tokomu, lalu tekan Enter.

```text
Buat file toko.txt berisi info tokoku:
Nama toko: Lemari Kedua
Jualan: jaket dan kemeja bekas pilihan
Pembeli: anak kuliah dan pekerja muda
Gaya bicara: santai, kayak ngobrol sama teman
Cara pesan: DM Instagram

Buat juga folder bahan dan hasil.
```

Benar kalau: Di folder toko ada toko.txt, folder bahan, dan folder hasil.

Memakai folder contoh dari repo ini? Langkah 1 dan 5 sudah jadi. Buka folder `toko-contoh`, lalu ganti isi `toko.txt`.

Lanjut: [Foto katalog](1-foto-katalog.md)
