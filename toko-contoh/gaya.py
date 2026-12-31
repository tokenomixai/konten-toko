# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["rembg[cpu]>=2.0.60", "pillow>=10", "pillow-heif>=0.18"]
# ///
"""Pakai adegan dari ai-video-library: ambil, ubah tulisannya, lalu jadikan video. Jalan di komputer sendiri.

uv run gaya.py cari "object" [--di animations]           daftar adegan
uv run gaya.py potong bahan/foto/IMG_2101.jpg            foto barang tanpa latar (PNG)
uv run gaya.py ambil anim-cg-object-disc [--nama hook]   salin ke hasil/gaya/hook, tampilkan yang bisa diubah
uv run gaya.py jadi hook barang penutup --musik mus-chillhop-bed --keluar hasil/promo.mp4

Yang diubah hanya blok CONFIG di hasil/gaya/<nama>/index.html. Butuh Node.js dan FFmpeg.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys

SINI = pathlib.Path(__file__).resolve().parent
PUSTAKA = SINI / "ai-video-library"
GAYA = pathlib.Path("hasil/gaya")
LIB = [sys.executable, str(PUSTAKA / "skill/scripts/lib.py")]


def jalan(*perintah, **k):
    r = subprocess.run([str(x) for x in perintah], **k)
    if r.returncode:
        sys.exit(f"Gagal: {' '.join(map(str, perintah[:4]))}\n{(r.stderr or '')[-800:] if k.get('text') else ''}")
    return r


def alat(nama, pesan):
    return shutil.which(nama) or sys.exit(pesan)


def halaman(nama):
    f = GAYA / nama / "index.html"
    return f if f.exists() else sys.exit(f"{f} belum ada. Jalankan dulu: uv run gaya.py ambil <id> --nama {nama}")


def cari(a):
    jalan(*LIB, "find", *a.kata, *(["--in", a.di] if a.di else []), "--max", "15")


def potong(a):
    from PIL import Image, ImageOps
    from pillow_heif import register_heif_opener
    from rembg import new_session, remove

    register_heif_opener()
    sesi = new_session("birefnet-general-lite")
    tuju = pathlib.Path("hasil/potong")
    tuju.mkdir(parents=True, exist_ok=True)
    for f in a.foto:
        if not f.exists():
            sys.exit(f"{f} tidak ada")
        g = remove(ImageOps.exif_transpose(Image.open(f)).convert("RGB"), session=sesi)
        kotak = g.getchannel("A").point(lambda v: 255 * (v > 12)).getbbox()
        if not kotak:
            sys.exit(f"{f}: barangnya tidak ketemu, coba foto lain")
        g = g.crop(kotak)
        g.thumbnail((1400, 1400))
        g.save(tuju / f"{f.stem}.png")
        print(f"jadi  {tuju / f.stem}.png  {g.width}x{g.height}")


def ambil(a):
    katalog = json.loads((PUSTAKA / "catalog.json").read_text(encoding="utf-8"))["sections"]
    if not any(x["id"] == a.id for s in ("animations", "captions", "backgrounds") for x in katalog[s]):
        sys.exit(f"{a.id} bukan adegan. Cari dulu: uv run gaya.py cari <kata>, atau buka ai-video-library/index.html")
    nama = a.nama or a.id
    tuju = GAYA / nama
    if tuju.exists():
        sys.exit(f"{tuju} sudah ada. Ubah CONFIG di sana, atau pakai --nama lain")
    sementara = GAYA / f".{nama}"
    shutil.rmtree(sementara, ignore_errors=True)
    r = jalan(*LIB, "use", a.id, sementara, capture_output=True, text=True, encoding="utf-8")
    asal = pathlib.Path(re.search(r"copied to (.+\.html)", r.stdout)[1])
    asal.rename(asal.with_name("index.html"))
    shutil.move(asal.parent, tuju)
    shutil.rmtree(sementara)
    (tuju / "foto").mkdir()
    isi = (tuju / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const CONFIG = \{.*?\n?\s*\};", isi, re.S)
    print(f"{tuju / 'index.html'}\nTaruh fotomu di {tuju / 'foto'}, lalu tulis foto/<nama file> di CONFIG.\n\n{m[0] if m else 'Tanpa CONFIG: ubah tulisannya langsung di file itu.'}")


def jadi(a):
    npx = alat("npx", "Node.js belum terpasang. Ambil di https://nodejs.org")
    ff = alat("ffmpeg", "FFmpeg belum terpasang")
    lagu = None
    if a.musik:
        lagu = PUSTAKA / "music" / f"{a.musik.removeprefix('mus-')}.mp3"
        if not lagu.exists():
            sys.exit(f"Musik {a.musik} tidak ada. Lihat daftarnya: uv run gaya.py cari --di music")
    potongan = []
    for n in a.nama:
        f = halaman(n)
        out = GAYA / f"{n}.mp4"
        if not out.exists() or out.stat().st_mtime < max(x.stat().st_mtime for x in f.parent.rglob("*") if x.is_file()):
            jalan(npx, "-y", "hyperframes", "render", f.parent, "-o", out.resolve())
        potongan.append(out)
    a.keluar.parent.mkdir(parents=True, exist_ok=True)
    masuk = [y for x in potongan for y in ("-i", x)]
    n = len(potongan)
    rapi = "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p"
    saring = "".join(f"[{i}:v]{rapi}[v{i}];" for i in range(n)) + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]"
    suara = []
    if lagu:
        lama = sum(float(jalan("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", x, capture_output=True, text=True).stdout) for x in potongan)
        masuk += ["-stream_loop", "-1", "-i", lagu]
        saring += f";[{n}:a]atrim=0:{lama:.3f},afade=t=out:st={max(0, lama - 0.8):.3f}:d=0.8[a]"
        suara = ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    jalan(ff, "-v", "error", "-y", *masuk, "-filter_complex", saring, "-map", "[v]", *suara, "-c:v", "libx264", "-crf", "19", "-movflags", "+faststart", a.keluar)
    print(f"\n{n} adegan jadi video. Buka {a.keluar}")


p = argparse.ArgumentParser()
s = p.add_subparsers(dest="perintah", required=True)
x = s.add_parser("cari"); x.add_argument("kata", nargs="*"); x.add_argument("--di", choices=["animations", "captions", "backgrounds", "themes", "music", "sfx", "assets"]); x.set_defaults(f=cari)
x = s.add_parser("potong"); x.add_argument("foto", nargs="+", type=pathlib.Path); x.set_defaults(f=potong)
x = s.add_parser("ambil"); x.add_argument("id"); x.add_argument("--nama"); x.set_defaults(f=ambil)
x = s.add_parser("jadi"); x.add_argument("nama", nargs="+"); x.add_argument("--musik"); x.add_argument("--keluar", type=pathlib.Path, default=pathlib.Path("hasil/gaya.mp4")); x.set_defaults(f=jadi)
a = p.parse_args()
if not PUSTAKA.exists():
    sys.exit("Folder ai-video-library tidak ada. Unduh ulang ZIP konten-toko")
a.f(a)
