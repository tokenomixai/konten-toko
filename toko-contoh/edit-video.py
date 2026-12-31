# /// script
# requires-python = ">=3.10"
# ///
"""Video mentah jadi video vertikal: hook di depan, b-roll, subtitle, musik. Jalan di komputer sendiri.

Lihat kalimatnya dulu:
  uv run edit-video.py bahan/jaket.mp4
Lalu susun, pakai nomor kalimatnya:
  uv run edit-video.py bahan/jaket.mp4 --hook 6 --isi 3,5,7,8 --judul "Pudar asli" \\
    --broll 3=bahan/b-roll/label.mp4 --betulkan Jakat=Jaket --musik mus-chillhop-bed

Kalimat yang nomornya tidak disebut akan dibuang. Video asli tidak diubah. Memakai ffmpeg-skill.
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

p = argparse.ArgumentParser()
p.add_argument("video", type=pathlib.Path)
p.add_argument("--hook", help="nomor kalimat untuk ditaruh paling depan, misal 6")
p.add_argument("--isi", help="nomor kalimat sisanya, termasuk penutup, misal 3,5,7,8")
p.add_argument("--judul", help="tulisan pendek di detik-detik pertama")
p.add_argument("--broll", action="append", default=[], metavar="NOMOR=FILE", help="boleh diulang")
p.add_argument("--betulkan", action="append", default=[], metavar="SALAH=BENAR", help="boleh diulang, satu kata")
p.add_argument("--musik", help="kode dari video.byap.dev, misal mus-chillhop-bed")
p.add_argument("--bahasa", default="id")
p.add_argument("--keluar", type=pathlib.Path)
a = p.parse_args()

npx = shutil.which("npx")
if not npx:
    sys.exit("Node.js belum terpasang. Ambil di https://nodejs.org")
if not a.video.exists():
    sys.exit(f"{a.video} tidak ada")


def alat(*arg):
    h = subprocess.run([npx, "-y", "ffmpeg-skill", *map(str, arg)], capture_output=True, text=True, encoding="utf-8")
    if h.returncode:
        sys.exit(f"Gagal di langkah {arg[0]}:\n{(h.stderr or h.stdout)[-1500:]}")
    return h.stdout


def kalimat(video):
    return json.loads(alat("make", "short", video, "--sentences", "--language", a.bahasa, "--json"))["sentences"]


semua = {n: (detik, teks) for n, detik, teks in kalimat(a.video)}
if not (a.hook and a.isi):
    for n, (detik, teks) in semua.items():
        print(f"{n:>3}  {detik:4.1f} dtk  {teks}")
    sys.exit()


def nomor(s):
    try:
        daftar = [int(x) for x in s.split(",")]
    except ValueError:
        sys.exit(f"Tulis nomor dipisah koma, misal 3,5,7. Yang ditulis: {s}")
    salah = [n for n in daftar if n not in semua]
    if salah:
        sys.exit(f"Tidak ada kalimat nomor {salah}. Yang ada: 1 sampai {len(semua)}")
    return sorted(set(daftar))  # di dalam satu klip, urutannya selalu ikut video asli


hook, isi = nomor(a.hook), nomor(a.isi)
if set(hook) & set(isi):
    sys.exit("Ada nomor yang sama di --hook dan --isi, kalimatnya akan terdengar dua kali")
sisipan = []
for b in a.broll:
    n, _, berkas = b.partition("=")
    if not n.strip().isdigit() or int(n) not in hook + isi:
        sys.exit(f"--broll {b}: nomornya harus dipakai di --hook atau --isi")
    if not pathlib.Path(berkas).is_file():  # AI sering menulis nama file saja
        berkas = f"bahan/b-roll/{berkas}"
    if not pathlib.Path(berkas).is_file():
        sys.exit(f"--broll {b}: file-nya tidak ada, di sini maupun di bahan/b-roll")
    sisipan.append((int(n), berkas))
if any(b.count("=") != 1 for b in a.betulkan):
    sys.exit("--betulkan ditulis SALAH=BENAR, misal Jakat=Jaket")

lagu = None
if a.musik:
    subprocess.run([npx, "-y", "ai-video-library", "add", a.musik, "./musik"], check=True, stdout=subprocess.DEVNULL)
    lagu = next(pathlib.Path("musik").rglob(f"{a.musik.removeprefix('mus-')}.mp3"), None)
    if not lagu:
        sys.exit(f"Musik {a.musik} tidak ketemu di folder musik")

keluar = a.keluar or pathlib.Path("hasil") / f"{a.video.stem}-jadi.mp4"
if keluar.resolve() == a.video.resolve():
    sys.exit("File hasil harus beda dari video asli")
keluar.parent.mkdir(parents=True, exist_ok=True)

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    for nama, daftar in (("hook", hook), ("isi", isi)):
        alat("make", "short", a.video, "--keep", ",".join(map(str, daftar)), "--captions", "off", "--language", a.bahasa, "-o", t / f"{nama}.mp4")
    alat("join", t / "hook.mp4", t / "isi.mp4", "-o", t / "gabung.mp4")
    kini = t / "gabung.mp4"

    if sisipan:
        # perkiraan: letak kalimat dihitung dari panjang kalimat sebelumnya
        mulai, jalan = {}, 0.0
        for n in hook + isi:
            mulai[n] = jalan
            jalan += semua[n][0]
        arg = []
        for n, berkas in sisipan:
            arg += ["--insert", berkas, "--at", f"{mulai[n] + 0.3:.2f}", "--duration", f"{max(1.0, min(3.0, semua[n][0] - 0.5)):.2f}"]
        alat("broll", kini, *arg, "-o", t / "broll.mp4")
        kini = t / "broll.mp4"

    terdengar = " ".join(k[2] for k in kalimat(kini)).lower()
    arg = []
    for b in a.betulkan:
        if b.split("=")[0].lower() in terdengar:
            arg += ["--fix", b]
        else:
            print(f"'{b.split('=')[0]}' tidak muncul di subtitle, jadi tidak perlu dibetulkan")
    if a.judul:
        arg += ["--title", a.judul]
    alat("make", "short", kini, "--keep-pauses", "--language", a.bahasa, *arg, "-o", t / "teks.mp4")
    kini = t / "teks.mp4"

    if lagu:
        alat("edit", kini, "--music", lagu, "-o", t / "musik.mp4")
        kini = t / "musik.mp4"
    shutil.copy(kini, keluar)

print(f"Jadi: {keluar}\nIsi suaranya, dari awal sampai akhir:")
for n in hook + isi:
    print(f"  {n:>3}  {semua[n][1]}")
