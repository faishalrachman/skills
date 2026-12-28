#!/usr/bin/env python3
"""Pemeriksa gaya humanizer-cs. Hanya membaca dan mencetak. Python 3.8+, stdlib.

Pemakaian: cek.py [--json] [--miring | --tegak] berkas.md [berkas2 ...]
--miring: istilah Inggris di dokumen Indonesia dimiringkan (bahasa-skills, EYD).
--tegak : istilah tegak, miring dianggap pelanggaran (docs/thesis-law, Writing Style.md).
Tanpa opsi: otomatis tegak bila jalur memuat "thesis-law", selain itu miring.
Keluar dengan kode 1 bila ada temuan KERAS.
"""
import json
import re
import sys

KERAS, TINJAU = "KERAS", "TINJAU"

PADANAN_KERAS = [
    "unduh", "unggah", "berkas", "tautan", "peramban", "galat", "tembolok", "peladen",
    "perangkat lunak", "perangkat keras", "kata sandi", "pangkalan data", "basis data",
    "jaringan saraf tiruan", "pembelajaran mesin", "pembelajaran mendalam",
    "pemrosesan bahasa alami", "temu kembali informasi", "himpunan data", "kumpulan data",
    "data latih", "data uji", "penyematan", "tangkapan layar", "pintasan", "surel",
    "luring", "daring", "gawai",
]
PADANAN_TINJAU = ["kecerdasan buatan", "antarmuka", "kode sumber", "sumber terbuka",
                  "peta jalan", "alur kerja", "pemangku kepentingan"]

SLOP_ID = ["krusial", "signifikan", "lanskap", "ekosistem", "sinergi", "holistik", "komprehensif",
           "inovatif", "solusi", "hiruk pikuk", "tonggak", "memanfaatkan", "mengoptimalkan",
           "pemanfaatan", "canggih", "mutakhir", "sangat", "benar-benar", "menyoroti",
           "menegaskan", "mencerminkan"]
SLOP_EN = ["leverage", "leverages", "leveraging", "seamless", "seamlessly", "robust", "delve",
           "delves", "crucial", "pivotal", "landscape", "paradigm", "cutting-edge",
           "comprehensive", "game-changer", "unlock", "empower", "streamline", "harness",
           "testament", "tapestry", "holistic"]

VERBA = ("train|deploy|commit|merge|push|clone|debug|embed|tune|fine-tune|parse|tokenize|"
         "retrieve|rerank|scrape|crawl|fetch|query|index|implement")
KLITIK = ("query|loss|server|cache|pipeline|baseline|benchmark|embedding|token|prompt|repo|"
          "branch|commit|endpoint|latency")

POLA = [
    (KERAS, "di-tanpa-hubung", re.compile(r"\bdi(?:%s)\b" % VERBA, re.I),
     "kata kerja Inggris berimbuhan di- perlu tanda hubung: di-train"),
    (KERAS, "klitik-tanpa-hubung", re.compile(r"\b(?:%s)(?:nya|lah|kah)\b" % KLITIK, re.I),
     "klitik pada kata Inggris perlu tanda hubung: query-nya"),
    (KERAS, "verba-tanpa-hubung", re.compile(r"\b(?:me|men|mem|meng|meny)(?:train|deploy|commit|merge|push|clone|debug|embed|parse|retrieve|rerank|fetch|query)\b", re.I),
     "verba aktif dari kata Inggris perlu tanda hubung (me-retrieve, men-deploy), atau pakai verba Indonesia umum"),
    (TINJAU, "plural-inggris", re.compile(r"\b(?:tiga|empat|lima|banyak|beberapa|dua|enam|semua)\s+\w+s\b", re.I),
     "plural Inggris dalam klausa Indonesia; cek apakah nama artefak"),
    (TINJAU, "pembuka-era", re.compile(r"\b(?:di era|seiring (?:dengan )?perkembangan|dewasa ini|dalam beberapa tahun terakhir|in recent years)\b", re.I),
     "pembuka klise; mulai dari masalah spesifik"),
    (TINJAU, "penutup-ritual", re.compile(r"\b(?:sebagai kesimpulan|kesimpulannya|secara keseluruhan|demikianlah|semoga bermanfaat|semoga membantu|in conclusion|overall,)", re.I),
     "penutup ritual; berhenti di poin konkret"),
    (TINJAU, "kontras-kosong", re.compile(r"\b(?:bukan (?:hanya|sekadar|sekedar)[^.]{0,80}(?:melainkan|tetapi)|not just[^.]{0,80}but)", re.I),
     "kontras kosong; pertahankan hanya bila mencegah salah tafsir"),
    (TINJAU, "dapat-dilihat", re.compile(r"\b(?:dapat dilihat bahwa|perlu dicatat bahwa|perlu diketahui bahwa|it is worth noting)", re.I),
     "padding; nyatakan temuannya"),
    (TINJAU, "di-mana-relatif", re.compile(r"\b\w+ di mana \w+", re.I),
     "di mana sebagai kata ganti relatif; pakai yang atau tempat"),
    (TINJAU, "nominalisasi", re.compile(r"\bmelakukan (?:implementasi|pengujian|pelatihan|training|analisis|evaluasi|pengecekan)\b", re.I),
     "nominalisasi; pakai verba langsung"),
    (TINJAU, "klaim-tanpa-angka", re.compile(r"\b(?:jauh lebih|secara signifikan|significantly|scalable|state-of-the-art|extensive experiments)\b", re.I),
     "klaim performa; perlu metrik, data, pembanding"),
    (TINJAU, "jejak-chat", re.compile(r"^\s*(?:tentu[!,]|berikut adalah|great question|let me know|pertanyaan yang bagus)", re.I),
     "jejak asisten chat"),
]

ISTILAH_INGGRIS = ["training set", "test set", "knowledge graph", "ground truth", "neural network",
    "machine learning", "deep learning", "fine-tuning", "training", "embedding", "retrieval", "reranking",
    "pipeline", "cache", "latency", "throughput", "query", "baseline", "benchmark", "ablation",
    "overfitting", "chunking", "ranking", "recall", "precision", "endpoint", "request", "response",
    "prompt", "token", "checkpoint", "hyperparameter", "feature", "framework", "library", "commit",
    "branch", "merge", "bug", "deploy", "train", "fine-tune", "inference", "trade-off"]

EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
ITALIK = re.compile(r"(?<![\*\w])\*(?!\s|\*)([^*\n]+?)(?<!\s)\*(?!\*)|(?<![_\w])_(?!\s|_)([^_\n]+?)(?<!\s)_(?![_\w])")
EMDASH = re.compile(r"—| -- ")


def bersihkan(teks):
    """Ganti zona terlindungi dengan spasi, panjang tetap agar kolom tetap benar."""
    def kosong(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    teks = re.sub(r"\A---\n.*?\n---\n", kosong, teks, flags=re.S)
    teks = re.sub(r"```.*?```", kosong, teks, flags=re.S)
    teks = re.sub(r"`[^`\n]+`", kosong, teks)
    teks = re.sub(r"https?://\S+", kosong, teks)
    teks = re.sub(r"\[\[[^\]]+\]\]", kosong, teks)
    teks = re.sub(r"^\s*>.*$", lambda m: m.group(0), teks, flags=re.M)
    return teks


def kata(daftar):
    return re.compile(r"\b(?:%s)\b" % "|".join(re.escape(k) for k in sorted(daftar, key=len, reverse=True)), re.I)


def kosongkan_miring(teks):
    return ITALIK.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), teks)


def periksa(teks, miring=True):
    bersih = bersihkan(teks)
    temuan = []

    def tambah(level, kode, m, saran):
        awal = bersih.rfind("\n", 0, m.start()) + 1
        baris = bersih.count("\n", 0, m.start()) + 1
        temuan.append({"level": level, "kode": kode, "baris": baris, "kolom": m.start() - awal + 1,
                       "teks": m.group(0).strip()[:60], "saran": saran})

    for m in kata(PADANAN_KERAS).finditer(bersih):
        tambah(KERAS, "padanan-paksa", m, "istilah CS ditulis Inggris (lihat istilah-cs.md); abaikan bila mengutip")
    for m in kata(PADANAN_TINJAU).finditer(bersih):
        tambah(TINJAU, "padanan-ragu", m, "pilih satu bentuk per dokumen; CS as-is lebih disukai")
    for m in kata(SLOP_ID + SLOP_EN).finditer(bersih):
        tambah(TINJAU, "kata-slop", m, "ganti dengan fakta, angka, atau mekanisme; pertahankan bila istilah teknis")
    for level, kode, pola, saran in POLA:
        for m in pola.finditer(bersih):
            tambah(level, kode, m, saran)
    if miring:
        tegak = kosongkan_miring(bersih)
        for m in kata(ISTILAH_INGGRIS).finditer(tegak):
            tambah(TINJAU, "istilah-tegak", m, "istilah Inggris di dokumen Indonesia dimiringkan; abaikan bila nama artefak atau dokumen Inggris")
    else:
        for m in ITALIK.finditer(bersih):
            tambah(KERAS, "huruf-miring", m, "dokumen ini meminta istilah teknis tegak, tanpa miring")
    for m in re.finditer(r"\bgold(?:[- ](?:label|target|standard))?\b", bersih, re.I):
        tambah(TINJAU, "gold", m, "pakai ground truth, bukan gold")
    for m in EMOJI.finditer(bersih):
        tambah(KERAS, "emoji", m, "tanpa emoji")
    for m in re.finditer(r"!", bersih):
        tambah(KERAS, "tanda-seru", m, "tanpa tanda seru")
    dash = list(EMDASH.finditer(bersih))
    for m in dash[1:]:
        tambah(KERAS, "em-dash", m, "em dash maksimal satu per dokumen")
    for m in re.finditer(r"\b\d+,\d+\s?%", bersih):
        tambah(KERAS, "desimal-koma", m, "desimal pakai titik: 82.6%")
    temuan.sort(key=lambda t: (t["baris"], t["kolom"]))
    return temuan


def main(argv):
    as_json = "--json" in argv
    mode = "miring" if "--miring" in argv else "tegak" if "--tegak" in argv else None
    argv = [a for a in argv if a not in ("--json", "--miring", "--tegak")]
    if not argv:
        print(__doc__)
        return 2
    ada_keras = False
    hasil = {}
    for nama in argv:
        with open(nama, encoding="utf-8") as f:
            m = mode or ("tegak" if "thesis-law" in nama else "miring")
            hasil[nama] = periksa(f.read(), miring=(m == "miring"))
        ada_keras = ada_keras or any(t["level"] == KERAS for t in hasil[nama])
    if as_json:
        print(json.dumps(hasil, ensure_ascii=False, indent=2))
    else:
        for nama, temuan in hasil.items():
            for t in temuan:
                print("%s:%d:%d %s [%s] %r -> %s" % (nama, t["baris"], t["kolom"], t["level"], t["kode"], t["teks"], t["saran"]))
            k = sum(1 for t in temuan if t["level"] == KERAS)
            print("%s: KERAS %d, TINJAU %d" % (nama, k, len(temuan) - k))
    return 1 if ada_keras else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
