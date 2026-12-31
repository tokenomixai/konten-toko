# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["rembg[cpu]>=2.0.60", "pillow>=10", "pillow-heif>=0.18"]
# ///
"""Pakai adegan dari ai-video-library: ambil, ubah tulisannya, lalu jadikan video. Jalan di komputer sendiri.

uv run gaya.py promo --pembuka "Baru masuk." --barang "IMG_2101.jpg=Jaket denim, biru muda" --penutup "Mau? DM aja."
                                                         sekali jalan, --barang boleh diulang
uv run gaya.py cari "object" [--di animations]           daftar adegan
uv run gaya.py potong bahan/foto/IMG_2101.jpg            foto barang tanpa latar (PNG)
uv run gaya.py ambil anim-cg-object-disc [--nama hook]   salin ke hasil/gaya/hook, tampilkan yang bisa diubah
uv run gaya.py jadi hook barang penutup --musik mus-chillhop-bed --keluar hasil/promo.mp4
uv run gaya.py tempel teks bahan/jaket.mp4 --mulai 2     gaya teks di atas videomu
uv run gaya.py efek hasil/promo.mp4 sfx-whoosh@2.6 sfx-ding@5
uv run gaya.py film starter-saas-launch-16x9             film utuh melebar, ubah CONFIG lalu jadi
uv run gaya.py latar bg-studio-radial-vignette bahan/foto/IMG_2101.jpg --judul "Jaket denim"

Yang diubah hanya blok CONFIG di hasil/gaya/<nama>/index.html. Butuh Node.js dan FFmpeg.
"""
import argparse
import html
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
    tuju = pathlib.Path("hasil/potong")
    perlu = [f for f in a.foto if not (f.exists() and (tuju / f"{f.stem}.png").exists() and (tuju / f"{f.stem}.png").stat().st_mtime > f.stat().st_mtime)]
    if not perlu:
        return
    from PIL import Image, ImageOps
    from pillow_heif import register_heif_opener
    from rembg import new_session, remove

    register_heif_opener()
    sesi = new_session("birefnet-general-lite")
    tuju.mkdir(parents=True, exist_ok=True)
    for f in perlu:
        if not f.exists():
            sys.exit(f"{f} tidak ada")
        g = remove(ImageOps.exif_transpose(Image.open(f)).convert("RGB"), session=sesi)
        kotak = g.getchannel("A").point(lambda v: 255 * (v > 12)).getbbox()
        if not kotak:
            sys.exit(f"{f}: barangnya tidak ketemu, coba foto lain")
        g = g.crop(kotak)
        g.thumbnail((1400, 1400))
        # disimpan lewat nama sementara: proses yang terhenti tidak meninggalkan gambar rusak
        g.save(tuju / f".{f.stem}.png")
        (tuju / f".{f.stem}.png").replace(tuju / f"{f.stem}.png")
        print(f"jadi  {tuju / f.stem}.png  {g.width}x{g.height}")


def ambil(a, diam=False):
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
    if diam:
        return
    teks = (tuju / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const CONFIG = \{.*?\n?\s*\};", teks, re.S)
    print(f"{tuju / 'index.html'}\nTaruh fotomu di {tuju / 'foto'}, lalu tulis foto/<nama file> di CONFIG.\n\n{m[0] if m else 'Tanpa CONFIG: ubah tulisannya langsung di file itu.'}")


def isi(nama, id_, config, gaya=""):
    shutil.rmtree(GAYA / nama, ignore_errors=True)
    ambil(argparse.Namespace(id=id_, nama=nama), diam=True)
    f = halaman(nama)
    teks, n = re.subn(r"const CONFIG = \{.*?\n?\s*\};", lambda _: f"const CONFIG = {json.dumps(config, ensure_ascii=False)};", f.read_text(encoding="utf-8"), count=1, flags=re.S)
    if not n:
        sys.exit(f"CONFIG di {f} tidak ketemu")
    f.write_text(teks.replace("</head>", gaya + "</head>", 1), encoding="utf-8")


def promo(a):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", a.warna):
        sys.exit('--warna pakai kode seperti "#0a6cf0"')

    def dua(teks, apa):
        kata = teks.split()
        if len(kata) < 2:
            sys.exit(f'{apa} "{teks}" minimal dua kata')
        return kata[0], " ".join(kata[1:])

    toko = pathlib.Path("toko.txt")
    m = re.search(r"^Nama toko:\s*(.+)$", toko.read_text(encoding="utf-8"), re.M) if toko.exists() else None
    buka, tutup = dua(a.pembuka, "Pembuka"), dua(a.penutup, "Penutup")
    barang = []
    for b in a.barang:
        file, _, ket = b.partition("=")
        nama, _, kecil = (x.strip() for x in ket.partition(","))
        foto = pathlib.Path("bahan/foto") / file.strip()
        if not foto.exists():
            sys.exit(f"{foto} tidak ada")
        if not nama or len(nama) > 14:
            sys.exit(f'Nama barang "{nama}" harus 1 sampai 14 huruf supaya muat. Contoh: "{file}=Jaket denim, biru muda"')
        if len({foto.stem, *(f.stem for f, _, _ in barang)}) <= len(barang):
            sys.exit(f"{foto.name} disebut dua kali")
        barang.append((foto, nama.upper(), kecil))
    potong(argparse.Namespace(foto=[f for f, _, _ in barang]))
    r, h, b = (int(a.warna[i:i + 2], 16) for i in (1, 3, 5))
    terang = "<style>.g-color{color:#fff!important}</style>" if 0.299 * r + 0.587 * h + 0.114 * b < 110 else ""
    tampil = {"color": a.warna, "second": 0.42, "shrink": 1.35}
    isi("promo-pembuka", "anim-sw-slam-hook", {**tampil, "top": buka[0], "bottom": buka[1], "note": html.escape(m[1].strip()) if m else ""}, terang)
    isi("promo-penutup", "anim-sw-slam-hook", {**tampil, "top": tutup[0], "bottom": tutup[1], "note": html.escape(m[1].strip()) if m else ""}, terang)
    nama = ["promo-pembuka"]
    for i, (foto, judul, kecil) in enumerate(barang, 1):
        baris = [{"base": 556, "cx": 540, "words": [{"t": judul, "k": "h", "f": "blue", "at": 0.28, "d": 0.2}]}]
        if kecil:
            baris.insert(0, {"base": 441, "cx": 540, "words": [{"t": kecil, "in": "slide", "at": 0.02, "d": 0.25}]})
        isi(f"promo-{i}", "anim-cg-object-disc", {"dur": 3, "object": f"foto/{foto.stem}.png", "symbol": "", "deco": "arcs", "lines": baris}, f"<style>.cg-disc{{background:{a.warna}!important}}.f-blue,.f-blue *{{color:{a.warna}!important;-webkit-text-fill-color:{a.warna}!important}}</style>")
        shutil.copy(pathlib.Path("hasil/potong") / f"{foto.stem}.png", GAYA / f"promo-{i}" / "foto")
        nama.append(f"promo-{i}")
    jadi(argparse.Namespace(nama=[*nama, "promo-penutup"], musik=a.musik, keluar=a.keluar))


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


def latar(a):
    katalog = json.loads((PUSTAKA / "catalog.json").read_text(encoding="utf-8"))["sections"]["backgrounds"]
    x = next((x for x in katalog if x["id"] == a.id), None) or sys.exit("Pilih salah satu: " + ", ".join(x["id"] for x in katalog))
    potong(argparse.Namespace(foto=[a.foto]))
    nama = f"latar-{x['slug']}-{a.foto.stem}"
    shutil.rmtree(GAYA / nama, ignore_errors=True)
    ambil(argparse.Namespace(id=a.id, nama=nama), diam=True)
    f = halaman(nama)
    shutil.copy(pathlib.Path("hasil/potong") / f"{a.foto.stem}.png", f.parent / "foto")
    shutil.copy(PUSTAKA / "assets/vendor/gsap.min.js", f.parent)
    # warna tulisan mengikuti terang gelapnya bagian atas latar
    from PIL import Image

    with Image.open(PUSTAKA / x["poster"]) as poster:
        atas = poster.convert("L").resize((1, 8)).getpixel((0, 1))
    tinta = "#ffffff" if atas < 140 else "#141414"
    ukuran = min(150, int(1500 / max(1, len(a.judul))))
    isi = f"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden}}
#toko iframe{{position:absolute;inset:0;width:1080px;height:1920px;border:0}}
#toko{{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden;z-index:99}}
#toko h1{{position:absolute;left:60px;width:960px;top:260px;margin:0;text-align:center;font:800 {ukuran}px/1.05 Inter,"Helvetica Neue",Arial,sans-serif;letter-spacing:-.04em;color:{tinta}}}
#toko img{{position:absolute;left:110px;top:580px;width:860px;height:900px;object-fit:contain;filter:drop-shadow(0 30px 34px rgba(0,0,0,.35))}}
</style></head><body>
<div id="toko" data-composition-id="main" data-start="0" data-duration="3" data-fps="30" data-width="1080" data-height="1920">
<iframe src="latar.html" title=""></iframe>
<h1>{html.escape(a.judul)}</h1><img src="foto/{html.escape(a.foto.stem)}.png" alt="">
</div>
<script src="gsap.min.js"></script>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#toko img", {{ y: 500, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.8, ease: "power3.out" }}, 0);
tl.fromTo("#toko h1", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 0.35);
tl.fromTo("#toko img", {{ scale: 1 }}, {{ scale: 1.05, duration: 2.2, ease: "none" }}, 0.8);
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script></body></html>
"""
    f.replace(f.with_name("latar.html"))
    f.write_text(isi, encoding="utf-8")
    jadi(argparse.Namespace(nama=[nama], musik=a.musik, keluar=a.keluar or pathlib.Path("hasil") / f"{nama}.mp4"))


def tujuan(video, akhiran):
    if not video.exists():
        sys.exit(f"{video} tidak ada")
    alat("ffmpeg", "FFmpeg belum terpasang")
    pathlib.Path("hasil").mkdir(exist_ok=True)
    return pathlib.Path("hasil") / f"{video.stem}-{akhiran}.mp4"


def tempel(a):
    npx = alat("npx", "Node.js belum terpasang. Ambil di https://nodejs.org")
    f = halaman(a.nama)
    keluar = tujuan(a.video, "teks")
    # salinan tanpa orang dan latar contoh, supaya yang tersisa cuma tulisannya
    salinan = GAYA / f".{a.nama}"
    shutil.rmtree(salinan, ignore_errors=True)
    shutil.copytree(f.parent, salinan)
    h = salinan / "index.html"
    h.write_text(h.read_text(encoding="utf-8").replace("</head>", "<style>html,body,[data-composition-id]{background:transparent!important}img,video,[class*=grain],[class*=foot],[class*=vignette]{display:none!important}</style></head>", 1), encoding="utf-8")
    lapis = GAYA / f"{a.nama}.mov"
    jalan(npx, "-y", "hyperframes", "render", salinan, "--format", "mov", "-o", lapis.resolve())
    shutil.rmtree(salinan)
    saring = f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v];[1:v]setpts=PTS+{a.mulai}/TB[t];[v][t]overlay=eof_action=pass,format=yuv420p[o]"
    jalan("ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", lapis, "-filter_complex", saring, "-map", "[o]", "-map", "0:a?", "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-movflags", "+faststart", keluar)
    print(f"\nTulisan sudah menempel. Buka {keluar}")


def efek(a):
    keluar = tujuan(a.video, "efek")
    ada = jalan("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", a.video, capture_output=True, text=True).stdout.strip()
    masuk, saring, label = ["-i", a.video], "", "[0:a]" if ada else ""
    for i, e in enumerate(a.efek, 1):
        m = re.fullmatch(r"(?:sfx-)?([\w-]+)@(\d+(?:\.\d+)?)", e)
        suara = PUSTAKA / "sfx/synth" / f"{m[1]}.mp3" if m else None
        if not suara or not suara.exists():
            sys.exit(f"{e} tidak dikenal. Contoh: sfx-whoosh@2.6. Daftarnya: uv run gaya.py cari --di sfx")
        masuk += ["-i", suara]
        saring += f"[{i}:a]adelay={int(float(m[2]) * 1000)}:all=1,volume={a.keras}[e{i}];"
        label += f"[e{i}]"
    saring += f"{label}amix=inputs={len(a.efek) + bool(ada)}:duration={'first' if ada else 'longest'}:normalize=0,alimiter=limit=0.95[a]"
    jalan("ffmpeg", "-v", "error", "-y", *masuk, "-filter_complex", saring, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", keluar)
    print(f"\n{len(a.efek)} efek suara terpasang. Buka {keluar}")


def film(a):
    katalog = json.loads((PUSTAKA / "catalog.json").read_text(encoding="utf-8"))["sections"]["starters"]
    x = next((x for x in katalog if x["id"] == a.id), None) or sys.exit("Pilih salah satu: " + ", ".join(x["id"] for x in katalog))
    tuju = pathlib.Path("hasil/film") / x["slug"]
    f = tuju / x["path"]
    if not a.jadi:
        if tuju.exists():
            sys.exit(f"{tuju} sudah ada. Ubah CONFIG di {f}, lalu: uv run gaya.py film {a.id} --jadi")
        jalan(*LIB, "use", a.id, tuju, stdout=subprocess.DEVNULL)
        print(f"Ubah CONFIG di {f}\nSemua nama, angka, dan kutipan di sana karangan, jadi wajib diganti.\nSesudah itu: uv run gaya.py film {a.id} --jadi")
        return
    if not f.exists():
        sys.exit(f"{f} belum ada. Jalankan dulu tanpa --jadi")
    keluar = pathlib.Path("hasil") / f"{x['slug']}.mp4"
    jalan(alat("npx", "Node.js belum terpasang. Ambil di https://nodejs.org"), "-y", "hyperframes", "render", f.parent, "-o", keluar.resolve())
    print(f"\nFilm jadi. Buka {keluar}")


p = argparse.ArgumentParser()
s = p.add_subparsers(dest="perintah", required=True)
x = s.add_parser("promo"); x.add_argument("--pembuka", required=True); x.add_argument("--barang", action="append", required=True); x.add_argument("--penutup", required=True); x.add_argument("--warna", default="#0a6cf0"); x.add_argument("--musik", default="mus-chillhop-bed"); x.add_argument("--keluar", type=pathlib.Path, default=pathlib.Path("hasil/video-bergaya.mp4")); x.set_defaults(f=promo)
x = s.add_parser("cari"); x.add_argument("kata", nargs="*"); x.add_argument("--di", choices=["animations", "captions", "backgrounds", "themes", "music", "sfx", "assets"]); x.set_defaults(f=cari)
x = s.add_parser("potong"); x.add_argument("foto", nargs="+", type=pathlib.Path); x.set_defaults(f=potong)
x = s.add_parser("ambil"); x.add_argument("id"); x.add_argument("--nama"); x.set_defaults(f=ambil)
x = s.add_parser("latar"); x.add_argument("id"); x.add_argument("foto", type=pathlib.Path); x.add_argument("--judul", required=True); x.add_argument("--musik"); x.add_argument("--keluar", type=pathlib.Path); x.set_defaults(f=latar)
x = s.add_parser("tempel"); x.add_argument("nama"); x.add_argument("video", type=pathlib.Path); x.add_argument("--mulai", type=float, default=0); x.set_defaults(f=tempel)
x = s.add_parser("efek"); x.add_argument("video", type=pathlib.Path); x.add_argument("efek", nargs="+"); x.add_argument("--keras", type=float, default=0.35); x.set_defaults(f=efek)
x = s.add_parser("film"); x.add_argument("id"); x.add_argument("--jadi", action="store_true"); x.set_defaults(f=film)
x = s.add_parser("jadi"); x.add_argument("nama", nargs="+"); x.add_argument("--musik"); x.add_argument("--keluar", type=pathlib.Path, default=pathlib.Path("hasil/gaya.mp4")); x.set_defaults(f=jadi)
a = p.parse_args()
if not PUSTAKA.exists():
    sys.exit("Folder ai-video-library tidak ada. Unduh ulang ZIP konten-toko")
a.f(a)
