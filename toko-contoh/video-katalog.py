# /// script
# requires-python = ">=3.10"
# ///
"""Foto katalog + daftar.csv jadi satu video vertikal, tanpa rekam apa pun. Jalan di komputer sendiri.

uv run video-katalog.py --penutup "Mau? DM aja." [--mulai JKT-006] [--jumlah 5]

Butuh hasil/katalog dari katalog.py, Node.js, dan FFmpeg. Tampilannya bisa diubah
di bagian <style> video-katalog/index.html, dan tetap dipakai saat dijalankan lagi.
"""
import argparse
import csv
import html
import pathlib
import re
import shutil
import subprocess
import sys

DETIK = 2.4  # cukup untuk membaca nama dan keterangan

p = argparse.ArgumentParser()
p.add_argument("--penutup", default="Mau? DM aja.")
p.add_argument("--jumlah", type=int, default=5)
p.add_argument("--mulai", help="kode barang pertama, misal JKT-006")
p.add_argument("--katalog", type=pathlib.Path, default=pathlib.Path("hasil/katalog"))
p.add_argument("--keluar", type=pathlib.Path, default=pathlib.Path("hasil/video-katalog.mp4"))
a = p.parse_args()

daftar = a.katalog / "daftar.csv"
ingat = a.katalog / "latar.txt"  # ditulis katalog.py
latar = ingat.read_text().strip() if ingat.exists() else "#EFECE6"
if not daftar.exists():
    sys.exit(f"{daftar} belum ada. Kerjakan dulu jalur Foto katalog.")
data = daftar.read_bytes()
try:
    teks = data.decode("utf-8-sig")
except UnicodeDecodeError:  # Excel di Windows
    teks = data.decode("cp1252")
baris = teks.splitlines()
pemisah = ";" if ";" in baris[0] else ","
barang = []
mulai = not a.mulai
for r in csv.DictReader(baris, delimiter=pemisah):
    r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, str)}
    mulai = mulai or r.get("kode") == a.mulai
    if not mulai:
        continue
    foto = a.katalog / f"{r.get('kode', '')}.jpg"
    if r.get("nama barang") and foto.exists():
        barang.append((foto, r["nama barang"], r.get("ukuran", ""), r.get("kondisi", "")))
    else:
        print(f"CEK   {r.get('kode', '?')}: nama kosong atau fotonya tidak ada, dilewati")
if not mulai:
    sys.exit(f"Kode {a.mulai} tidak ada di daftar.csv")
barang = barang[: a.jumlah]
if not barang:
    sys.exit("Belum ada barang yang bernama. Isi dulu kolom nama barang di daftar.csv.")

npx = shutil.which("npx")
if not npx:
    sys.exit("Node.js belum terpasang. Ambil di https://nodejs.org")
proyek = pathlib.Path("video-katalog")
if not proyek.exists():
    subprocess.run([npx, "-y", "hyperframes", "init", str(proyek), "--resolution", "portrait", "--non-interactive", "--skip-skills"], check=True)

halaman = proyek / "index.html"
# folder assets ada = proyek buatan skrip ini, jadi gaya yang sudah diubah pemiliknya dipertahankan
gaya_lama = re.search(r"<style>.*?</style>", halaman.read_text(encoding="utf-8"), re.S) if (proyek / "assets").exists() else None
(proyek / "assets").mkdir(exist_ok=True)

layar = []
for i, (foto, nama, ukuran, kondisi) in enumerate(barang):
    shutil.copy(foto, proyek / "assets" / foto.name)
    ket = " · ".join(x for x in (ukuran, kondisi.split(",")[0].strip()) if x)
    layar.append(
        f'<div id="s{i}" class="s clip" data-start="{i * DETIK:.1f}" data-duration="{DETIK}" data-track-index="0">'
        f'<img id="i{i}" src="assets/{html.escape(foto.name)}" alt="" />'
        f'<div class="t"><div class="w n">{html.escape(nama)}</div><div class="w k">{html.escape(ket)}</div></div></div>'
    )
n = len(barang)
layar.append(
    f'<div id="s{n}" class="s clip" data-start="{n * DETIK:.1f}" data-duration="{DETIK}" data-track-index="0">'
    f'<div class="t akhir"><div class="w n">{html.escape(a.penutup)}</div></div></div>'
)
isi = f"""<!doctype html>
<html lang="id" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body,#root{{width:1080px;height:1920px;overflow:hidden;background:{html.escape(latar)}}}
#root{{position:relative;font-family:Inter,sans-serif;color:#1c1a17}}
.s{{position:absolute;inset:0}}
.s img{{position:absolute;left:90px;top:500px;width:900px;height:1125px}}
.t{{position:absolute;left:120px;top:300px;width:800px}}
.n{{font-size:88px;font-weight:800;line-height:1.05;letter-spacing:-.04em}}
.k{{font-size:46px;font-weight:600;line-height:1.2;margin-top:14px;color:#5c554b}}
.akhir{{top:720px}}
.akhir .n{{font-size:150px;text-wrap:balance}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{(n + 1) * DETIK:.1f}" data-width="1080" data-height="1920">
{chr(10).join(layar)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
for (let i = 0; i <= {n}; i++) {{
  const t = i * {DETIK};
  if (i < {n}) tl.fromTo('#i' + i, {{ y: i ? 260 : 0, scale: i ? 0.86 : 1, rotation: i ? (i % 2 ? 5 : -5) : 0 }}, {{ y: 0, scale: 1, rotation: 0, duration: 0.5, ease: 'back.out(1.5)' }}, t);
  tl.fromTo('#s' + i + ' .w', {{ opacity: i ? 0 : 1, y: i ? 36 : 0 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: 'power3.out', stagger: 0.12 }}, t + 0.05);
}}
window.__timelines = window.__timelines || {{}};
window.__timelines['main'] = tl;
</script></body></html>
"""
if gaya_lama:
    isi = re.sub(r"<style>.*?</style>", lambda _: gaya_lama[0], isi, count=1, flags=re.S)
halaman.write_text(isi, encoding="utf-8")
a.keluar.parent.mkdir(parents=True, exist_ok=True)
subprocess.run([npx, "-y", "hyperframes", "render", str(proyek), "-o", str(a.keluar.resolve())], check=True)
print(f"\n{n} barang jadi video. Buka {a.keluar}")
