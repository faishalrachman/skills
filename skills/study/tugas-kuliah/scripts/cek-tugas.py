#!/usr/bin/env python3
"""Cek kerangka makalah dan slide terhadap ceklis tugas-kuliah.

Pemakaian: python3 cek-tugas.py <folder> [--build]
<folder> berisi makalah/ dan/atau slides/. Keluaran: daftar temuan per berkas.
Yang diperiksa mesin hanya sebagian ceklis; sisanya dibaca manusia (references/checklist.md).
"""
import re, sys, subprocess, pathlib

# Terpasang rata (.claude/skills/<skill>) atau berkelompok (skills/<grup>/<skill>).
SKILLS = pathlib.Path(__file__).resolve().parents[2]
CEK = SKILLS / "humanizer-cs/scripts/cek.py"
if not CEK.exists():
    CEK = SKILLS.parent / "writing/humanizer-cs/scripts/cek.py"

SLOP = r"\b(leverage|robust|novel|crucial|pivotal|delve|comprehensive|seamless|landscape|moreover|furthermore|paradigm|cutting-edge|krusial|holistik|komprehensif|inovatif|solusi|lanskap|memanfaatkan|pemanfaatan|mutakhir|canggih|sangat)\b"
PADANAN = r"\b(\w*unduh\w*|\w*unggah\w*|tautan|peramban|galat|tembolok|peladen|basis data|pangkalan data|himpunan data|kumpulan data|jaringan saraf tiruan|pembelajaran mesin|kecerdasan buatan)\b"
FRASA = r"(di era|dewasa ini|seiring perkembangan|perlu dicatat bahwa|dapat dilihat bahwa|bagian ini akan membahas|bab ini memuat|bab ini disusun|kesimpulannya|secara keseluruhan|in recent years|in conclusion|in this section)"
KONTRAS = r"(bukan sekadar|bukan sekedar|not just|not only|it'?s not)"
PENGUMUMAN = r"\b(ada (dua|tiga|empat|lima)|terdiri dari (dua|tiga|empat|lima)|there are (two|three|four|five))\b"

def strip(tex):
    tex = re.sub(r"(?m)(?<!\\)%.*$", "", tex)
    return tex

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = pathlib.Path(sys.argv[1])
    build = "--build" in sys.argv
    n = 0
    def tulis(f, ln, kode, pesan):
        nonlocal n
        n += 1
        print(f"{f}:{ln} [{kode}] {pesan}")

    bibs = {}
    for b in d.rglob("*.bib"):
        keys = set(re.findall(r"@\w+\{([^,\s]+),", b.read_text()))
        bibs[b.parent.name] = keys
    semua = set().union(*bibs.values()) if bibs else set()

    for f in sorted(d.rglob("*.tex")):
        raw = f.read_text()
        tex = strip(raw)
        rel = f.relative_to(d)
        for i, l in enumerate(tex.splitlines(), 1):
            for pat, kode, pesan in [
                (SLOP, "slop", "kata inflasi atau slop"),
                (PADANAN, "padanan", "padanan paksa; tulis istilah Inggris (istilah-cs.md)"),
                (FRASA, "frasa", "pembuka, penutup, atau meta kosong"),
                (KONTRAS, "kontras", "kontras kosong; tulis fakta kedua langsung"),
                (PENGUMUMAN, "hitung", "kalimat pengumuman jumlah; daftar bernomor sudah menunjukkannya"),
            ]:
                for m in re.finditer(pat, l, re.I):
                    tulis(rel, i, kode, f"'{m.group(0)}': {pesan}")
            if re.search(r"\bgold\b", l, re.I):
                tulis(rel, i, "istilah", "'gold' -> 'ground truth'")
        sisa = len(re.findall(r"\\isi\{", tex))
        if sisa:
            tulis(rel, 0, "isi", f"{sisa} penanda \\isi belum diisi")
        for k in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", tex):
            for key in k.split(","):
                key = key.strip()
                if semua and key not in semua:
                    tulis(rel, 0, "sitasi", f"kunci '{key}' tidak ada di .bib")
        if "documentclass" in raw and "beamer" in raw:
            frames = re.split(r"\\begin\{frame\}", tex)[1:]
            for k, fr in enumerate(frames, 1):
                judul = re.match(r"(?:\[[^\]]*\])*\{((?:[^{}]|\{[^{}]*\})*)\}", fr)
                j = judul.group(1) if judul else ""
                if judul and "\\isi" not in j and "bibliography" not in fr and len(j.split()) < 5:
                    tulis(rel, 0, "judul", f"frame {k}: judul '{j}' terlalu pendek; tulis pernyataan, bukan topik")
                if judul and j.rstrip().endswith("?"):
                    tulis(rel, 0, "judul", f"frame {k}: judul berupa pertanyaan; tulis pernyataan")
                if re.search(r"\\cite[pt]?\{", fr) and "\\asli{" not in fr:
                    tulis(rel, 0, "asli", f"frame {k}: ada sitasi tanpa \\asli{{teks asli}}{{halaman}}")
                if len(re.findall(r"\\item", fr)) > 5:
                    tulis(rel, 0, "padat", f"frame {k}: lebih dari 5 butir; pecah atau ganti gambar")
        else:
            teks = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", tex)
            for s in re.split(r"(?<=[.!?])\s+", teks):
                w = len(s.split())
                if w > 35:
                    tulis(rel, 0, "panjang", f"kalimat {w} kata: '{s[:60]}...'")
        if CEK.exists():
            r = subprocess.run([sys.executable, str(CEK), str(f)], capture_output=True, text=True)
            for l in r.stdout.splitlines():
                if "KERAS" in l and not re.search(r"tanda-seru|em-dash", l):
                    tulis(rel, 0, "cek.py", l.split("KERAS", 1)[1].strip())
    if build:
        for tex in sorted(d.glob("*/*.tex")):
            if re.search(r"\\documentclass", tex.read_text()):
                r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                                   cwd=tex.parent, capture_output=True, text=True)
                print(("build OK  " if r.returncode == 0 else "build GAGAL ") + str(tex.relative_to(d)))
                log = tex.with_suffix(".log")
                if log.exists():
                    ov = re.findall(r"Overfull \\[hv]box \(([\d.]+)pt", log.read_text())
                    if ov:
                        print(f"  {len(ov)} overfull, terbesar {max(map(float, ov)):.1f} pt")
    print(f"{n} temuan")

main()
