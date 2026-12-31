# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["rembg[cpu]>=2.0.60", "pillow>=10", "pillow-heif>=0.18"]
# ///
"""Foto barang apa adanya jadi foto katalog yang seragam. Jalan di komputer sendiri.

uv run katalog.py bahan/foto hasil/katalog [--latar "#EFECE6"] [--ulang]

Foto yang sudah jadi dilewati, jadi aman dijalankan lagi setiap ada foto baru.

Foto asli tidak diubah. Warna barang tidak disentuh, hanya latarnya yang diganti.
"""
import argparse
import pathlib
import sys

from PIL import Image, ImageChops, ImageFilter, ImageOps
from pillow_heif import register_heif_opener
from rembg import new_session, remove

L, T = 1080, 1350  # 4:5, ukuran feed Instagram
ISI = 0.80  # barang mengisi paling banyak 80% lebar atau tinggi

p = argparse.ArgumentParser()
p.add_argument("masuk", type=pathlib.Path)
p.add_argument("keluar", type=pathlib.Path)
p.add_argument("--latar", help="kode warna, misal #EFECE6. Kosong = pakai warna terakhir")
p.add_argument("--model", default="birefnet-general-lite", help="laptop lambat: u2net")
p.add_argument("--ulang", action="store_true", help="kerjakan ulang semuanya, misal setelah ganti latar")
a = p.parse_args()

register_heif_opener()
foto = sorted(f for f in a.masuk.iterdir() if f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".heic"})
if not foto:
    sys.exit(f"Tidak ada foto di {a.masuk}")
kembar = {f.stem for f in foto if sum(g.stem == f.stem for g in foto) > 1}
if kembar:
    sys.exit(f"Nama foto kembar, bedakan dulu: {', '.join(sorted(kembar))}")
if a.masuk.resolve() == a.keluar.resolve():
    sys.exit("Folder hasil harus beda dari folder foto asli")
a.keluar.mkdir(parents=True, exist_ok=True)
# warna latar diingat di sini, supaya foto baru selalu sama dengan foto lama
ingat = a.keluar / "latar.txt"
lama = ingat.read_text().strip() if ingat.exists() else None
latar = a.latar or lama or "#EFECE6"
if lama and latar.lower() != lama.lower() and not a.ulang:
    sys.exit(f"Foto yang sudah jadi memakai latar {lama}. Tambahkan --ulang supaya semuanya ikut ganti, atau hapus --latar.")
try:
    Image.new("RGB", (1, 1), latar)
except ValueError:
    sys.exit(f"{latar} bukan kode warna. Contoh: #EFECE6")
ingat.write_text(latar)
sesi = None
jadi, cek, lewat = [], [], 0

for f in foto:
    hasil = a.keluar / f"{f.stem}.jpg"
    if not a.ulang and hasil.exists() and hasil.stat().st_mtime > f.stat().st_mtime:
        jadi.append(Image.open(hasil))
        lewat += 1
        continue
    sesi = sesi or new_session(a.model)
    try:
        asli = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    except OSError:
        cek.append(f"{f.name}: file tidak bisa dibuka")
        continue
    barang = remove(asli, session=sesi)
    alpha = barang.getchannel("A")
    kotak = alpha.point(lambda v: 255 if v > 40 else 0).getbbox()
    luas = sum(alpha.histogram()[128:]) / (asli.width * asli.height)
    if not kotak or luas < 0.03:
        cek.append(f"{f.name}: barangnya tidak ketemu, foto ulang")
        continue
    if luas > 0.9:
        cek.append(f"{f.name}: latarnya mungkin ikut terbawa")
    if kotak[0] <= 2 or kotak[1] <= 2 or kotak[2] >= asli.width - 2 or kotak[3] >= asli.height - 2:
        cek.append(f"{f.name}: barangnya kena tepi foto, mungkin terpotong")
    barang = barang.crop(kotak)
    s = min(L * ISI / barang.width, T * ISI / barang.height)
    barang = barang.resize((max(1, round(barang.width * s)), max(1, round(barang.height * s))), Image.LANCZOS)
    x, y = (L - barang.width) // 2, (T - barang.height) // 2
    kanvas = Image.new("RGB", (L, T), latar)
    bayang = Image.new("L", (L, T))
    bayang.paste(barang.getchannel("A"), (x, y + 18))
    bayang = bayang.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.28))
    kanvas = Image.composite(ImageChops.multiply(kanvas, Image.new("RGB", (L, T), "#4a4540")), kanvas, bayang)
    kanvas.paste(barang, (x, y), barang)
    kanvas.save(hasil, quality=92)
    jadi.append(kanvas)
    print(f"jadi  {f.stem}.jpg", flush=True)

if jadi:
    # satu lembar untuk mengecek semuanya sekaligus, disusun seperti grid Instagram
    w, h = 360, 450
    lembar = Image.new("RGB", (w * 3 + 8, (h + 4) * -(-len(jadi) // 3) - 4), "white")
    for i, k in enumerate(jadi):
        lembar.paste(k.resize((w, h), Image.LANCZOS), (i % 3 * (w + 4), i // 3 * (h + 4)))
    lembar.save(a.keluar / "_lihat-semua.jpg", quality=88)
print(f"\n{len(jadi)} dari {len(foto)} foto jadi ({lewat} sudah ada sebelumnya). Buka {a.keluar / '_lihat-semua.jpg'}")
for c in cek:
    print("CEK  ", c)
