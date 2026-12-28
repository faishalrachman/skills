#!/usr/bin/env python3
"""Buat kerangka makalah dan slide dari template.

Contoh:
  python3 baru.py docs/metodologi-riset/Tugas-X --judul "Judul" --nama "Nama" --nim 123 \
      --matkul "Metodologi Riset" --bahasa id --jenis tugas
Hasil: <dir>/makalah/ dan <dir>/slides/. Placeholder isian ditandai [isi: ...] merah.
"""
import argparse, pathlib, shutil, sys

T = pathlib.Path(__file__).resolve().parent.parent / "template"

TEKS = {
    "id": dict(BAHASA="indonesian", H_PENDAHULUAN="Pendahuluan", H_PUSTAKA="Tinjauan Pustaka",
               H_METODE="Metode", H_HASIL="Hasil dan Pembahasan", H_KESIMPULAN="Kesimpulan",
               B1="Tokoh", B2="Premis", B3="Konflik", B4="Rancangan", B5="Yang belum selesai",
               T_RQ="Research question", T_H="Hipotesis", T_PUSTAKA="Daftar pustaka",
               JENIS={"tugas": "TUGAS KULIAH", "proposal": "SIDANG PROPOSAL TESIS", "sidang": "SIDANG"}),
    "en": dict(BAHASA="english", H_PENDAHULUAN="Introduction", H_PUSTAKA="Literature Review",
               H_METODE="Method", H_HASIL="Results and Discussion", H_KESIMPULAN="Conclusion",
               B1="Character", B2="Premise", B3="Conflict", B4="Design", B5="Still open",
               T_RQ="Research question", T_H="Hypothesis", T_PUSTAKA="References",
               JENIS={"tugas": "COURSE ASSIGNMENT", "proposal": "THESIS PROPOSAL DEFENSE", "sidang": "DEFENSE"}),
}

def main():
    a = argparse.ArgumentParser()
    a.add_argument("dir")
    a.add_argument("--judul", required=True)
    a.add_argument("--nama", required=True)
    a.add_argument("--nim", default="")
    a.add_argument("--matkul", default="")
    a.add_argument("--bahasa", choices=["id", "en"], default="id")
    a.add_argument("--jenis", choices=["tugas", "proposal", "sidang"], default="tugas")
    a.add_argument("--hanya", choices=["makalah", "slides"], help="buat salah satu saja")
    o = a.parse_args()
    out = pathlib.Path(o.dir)
    t = TEKS[o.bahasa]
    sub = {"@" + k + "@": v for k, v in t.items() if k != "JENIS"}
    sub.update({"@JENIS@": t["JENIS"][o.jenis], "@JUDUL@": o.judul, "@NAMA@": o.nama,
                "@NIM@": o.nim, "@MATKUL@": o.matkul})
    for bagian in ("makalah", "slides"):
        if o.hanya and o.hanya != bagian:
            continue
        tujuan = out / bagian
        if tujuan.exists() and any(tujuan.iterdir()):
            sys.exit(f"{tujuan} sudah berisi. Hapus atau pilih folder lain.")
        shutil.copytree(T / bagian, tujuan, dirs_exist_ok=True)
        for f in tujuan.rglob("*"):
            if f.suffix in (".tex", ".sty", ".md", ".bib"):
                s = f.read_text()
                for k, v in sub.items():
                    s = s.replace(k, v)
                f.write_text(s)
        print("dibuat:", tujuan)
    if o.bahasa == "en":
        print("catatan: teks panduan di dalam template berbahasa Indonesia; ganti sambil mengisi.")
    print("lanjut: isi semua [isi: ...], catat sumber di makalah/TRACE.md, lalu jalankan cek-tugas.py")

main()
