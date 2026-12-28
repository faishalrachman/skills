#!/usr/bin/env python3
"""Pengecek gaya essay-style. Hanya membaca dan mencetak. Python 3.8+, stdlib.

Pemakaian: cek_gaya.py [--sapaan KATA] [--aku gue|gua|saya] [--kutipan | --presentasi] [--json] berkas.md [...]
--sapaan    : sapaan di ujung klausa yang dipakai draf (bawaan coy; "kosong" bila tanpa sapaan).
--aku       : kata ganti orang pertama (bawaan gue; saya untuk audiens kelas dan formal).
--kutipan   : hanya periksa baris blockquote (">"), dipakai untuk korpus.md dan contoh.md.
--presentasi: berkas berformat naskah presentasi (## Slide n: judul / Slide: / Ucapan:).
              Ucapan diperiksa sebagai esai, slide diperiksa terhadap aturan references/presentasi.md.

Yang diperiksa hanya badan esai. Frontmatter, judul "# ...", dan semua teks mulai dari
baris "Catatan fakta" dibuang. Penanda panggung satu baris seperti [BUMPER] dan slot
[isi: ...] / [cek: ...] tidak dihitung sebagai kata.

KERAS : larangan gaya, perbaiki. TINJAU: takaran di luar rentang korpus, putuskan dari konteks.
Rentang takaran diturunkan dari references/korpus.md. Keluar dengan kode 1 bila ada KERAS.
"""
import argparse
import json
import re
import statistics
import sys

KERAS, TINJAU = "KERAS", "TINJAU"

GANTI_TERLARANG = ["saya", "aku", "kamu", "anda", "kau", "kami"]
GANTI_TERLARANG_SAYA = ["gue", "gua", "lu", "lo", "aku", "kamu", "anda", "kau", "kami"]
CAKAP_SLIDE = (r"gue|gua|lu|nggak|enggak|ngga|gak|kagak|banget|gitu|ya kan|tuh|nih|loh|"
               r"bikin|udah|emang|kayak")
JUDUL_TERLARANG = re.compile(r"^(?:agenda|outline|daftar isi|kesimpulan|ringkasan|rangkuman|"
                             r"terima kasih|thank you|penutup)\b", re.I)
KATA_PER_MENIT = 130
SAMBUNG_BAKU = [
    "oleh karena itu", "oleh sebab itu", "dengan demikian", "selain itu", "namun", "sehingga",
    "adapun", "merupakan", "di sisi lain", "lebih lanjut", "sementara itu", "akan tetapi",
    "secara keseluruhan", "kesimpulannya", "sebagai kesimpulan", "pada akhirnya",
    "perlu dicatat", "perlu diketahui", "tidak hanya", "bukan hanya", "melainkan",
    "di era", "dewasa ini", "seiring dengan", "hal ini", "tersebut di atas",
]
SALAM = re.compile(
    r"\b(?:halo|hallo|hai|hello|hi guys|assalamu|selamat (?:pagi|siang|sore|malam|datang)|"
    r"balik lagi (?:sama|bareng|dengan)|kembali lagi (?:sama|bareng|dengan)|"
    r"kali ini (?:kita|gue|gua) (?:akan|bakal|mau)|pada (?:video|tulisan|kesempatan) (?:kali )?ini)\b",
    re.I)
HIKMAH = re.compile(
    r"\b(?:dari sini kita (?:bisa )?belajar|pelajaran yang bisa (?:kita )?(?:ambil|petik)|"
    r"hikmahnya|moral (?:dari )?cerita|mari kita (?:renungkan|bersama))\b", re.I)
EN_SAMBUNG = re.compile(r"\b(?:basically|literally|which is|anyway|at the end of the day|so,)\b", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
EKOR = re.compile(r"\b(?:ya kan|kan|gitu loh|gitu ya|gitu|ya|tuh|nih|loh|aja|coba)[.,?]", re.I)
ULANG = re.compile(r"\b(?:sangat-sangat|bener-bener|benar-benar)\b", re.I)
NEGASI_CAKAP = re.compile(r"\b(?:nggak|enggak|gak|kagak|ngga|ga)\b", re.I)


def badan(teks, hanya_kutipan):
    teks = re.sub(r"\A---\n.*?\n---\n", "", teks, flags=re.S)
    baris = teks.split("\n")
    if hanya_kutipan:
        baris = [b[1:].strip() for b in baris if b.startswith(">")]
    keluar = []
    for b in baris:
        if re.match(r"\s*(?:#+\s*)?\**catatan fakta", b, re.I):
            break
        keluar.append(b)
    return keluar


def urai_presentasi(teks):
    """Kembalikan (baris ucapan, daftar slide). Slide: dict judul, isi, ucapan."""
    slides, ucapan, mode, kini = [], [], None, None
    for b in teks.split("\n"):
        m = re.match(r"##\s*Slide\s*\d*\s*[:.]?\s*(.*)", b.strip(), re.I)
        if m:
            kini = {"judul": m.group(1).strip(), "isi": [], "ucapan": []}
            slides.append(kini)
            ucapan.append("")
            mode = None
            continue
        if kini is None:
            continue
        s = b.strip()
        if re.fullmatch(r"slide\s*:", s, re.I):
            mode = "isi"
        elif re.fullmatch(r"ucapan\s*:", s, re.I):
            mode = "ucapan"
        elif mode == "isi" and s:
            kini["isi"].append(s)
        elif mode == "ucapan":
            kini["ucapan"].append(s)
            ucapan.append(s)
    return ucapan, slides


def periksa_slide(slides, sapaan, catat):
    cakap = CAKAP_SLIDE + ("|" + re.escape(sapaan) if sapaan else "")
    rx = re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % cakap, re.I)
    isi_slide = [s for s in slides if not re.match(r"(?:sumber|daftar pustaka|referensi)\b", s["judul"], re.I)]
    for i, s in enumerate(slides, 1):
        sumber = s not in isi_slide
        judul, isi = s["judul"], " ".join(s["isi"])
        ucap = " ".join(u for u in s["ucapan"] if not re.fullmatch(r"\[[^\]]*\]", u))
        if JUDUL_TERLARANG.match(judul):
            catat(KERAS, "slide-ritual", 'slide %d berjudul "%s"; ganti dengan pernyataan atau pertanyaan' % (i, judul))
        if not sumber:
            m = rx.search(judul + " \n " + isi)
            if m:
                catat(KERAS, "slide-cakap", 'slide %d memuat kata cakap "%s"; lapis cakap hanya di ucapan' % (i, m.group(0)))
            if len(kata(judul)) > 12:
                catat(TINJAU, "slide-judul", "judul slide %d berisi %d kata; paling banyak 12" % (i, len(kata(judul))))
            if len(kata(isi)) > 25 or len(s["isi"]) > 4:
                catat(TINJAU, "slide-padat", "isi slide %d: %d kata, %d baris; paling banyak 25 kata" % (i, len(kata(isi)), len(s["isi"])))
            n = len(kata(ucap))
            if n == 0:
                catat(TINJAU, "slide-bisu", "slide %d tanpa ucapan" % i)
            elif n > KATA_PER_MENIT:
                catat(TINJAU, "slide-lama", "ucapan slide %d berisi %d kata, lebih dari satu menit; pecah" % (i, n))
    if isi_slide:
        akhir = isi_slide[-1]
        if "?" not in akhir["judul"] + " ".join(akhir["ucapan"]):
            catat(TINJAU, "slide-akhir", "slide terakhir sebelum Sumber tidak memuat pertanyaan terbuka")
    if len(isi_slide) == len(slides):
        catat(TINJAU, "slide-sumber", 'tidak ada slide "Sumber"; tiap angka perlu sumber di footer atau slide akhir')
    return len(isi_slide)


def bersih(baris, sapaan):
    struktur = []
    isi = []
    for n, b in enumerate(baris, 1):
        s = b.strip()
        if not s:
            isi.append("")
            continue
        if re.match(r"#\s", s) and not any(x.strip() for x in isi):
            continue  # judul
        if re.fullmatch(r"\[[^\]]*\]", s):
            continue  # penanda panggung
        if re.match(r"(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|\|)", s):
            struktur.append((n, s[:60]))
        isi.append(s)
    teks = "\n".join(isi)
    teks = teks.replace("{sapaan}", sapaan or "")
    teks = re.sub(r"\[[^\]]*\]", " ", teks)
    teks = teks.replace("{", "").replace("}", "")
    return teks, struktur


def kalimat(teks):
    rata = re.sub(r"\s+", " ", teks).strip()
    pecah = re.split(r'(?<=[.?!])["”)]*\s+', rata)
    return [k.strip() for k in pecah if re.search(r"\w", k)]


def kata(s):
    return re.findall(r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9&'\-]*(?:[.,]\d+)*", s)


def periksa(jalur, sapaan, aku, hanya_kutipan, presentasi=False):
    mentah = open(jalur, encoding="utf-8").read()
    slides = []
    if presentasi:
        baris_ucapan, slides = urai_presentasi(mentah)
        teks, struktur = bersih(baris_ucapan, sapaan)
    else:
        teks, struktur = bersih(badan(mentah, hanya_kutipan), sapaan)
    kal = kalimat(teks)
    panjang = [len(kata(k)) for k in kal]
    panjang = [p for p in panjang if p]
    n = sum(panjang)
    temuan = []

    def catat(tingkat, kode, pesan):
        temuan.append({"tingkat": tingkat, "kode": kode, "pesan": pesan})

    if n < 150:
        catat(TINJAU, "terlalu-pendek", "badan esai %d kata; takaran tidak bermakna di bawah 150 kata" % n)
        if presentasi:
            periksa_slide(slides, sapaan, catat)
        return n, {}, temuan

    rendah = teks.lower()

    def hitung(pola):
        return len(re.findall(pola, teks, flags=re.I))

    def per1000(x):
        return round(x * 1000.0 / n, 1)

    # --- KERAS ---
    formal = aku == "saya"
    for g in (GANTI_TERLARANG_SAYA if formal else GANTI_TERLARANG):
        c = len(re.findall(r"(?<![\w-])%s(?![\w-])" % g, rendah))
        if c:
            saran = "pakai saya/kita/teman-teman" if formal else "pakai gue/lu/kalian/kita"
            catat(KERAS, "kata-ganti", '"%s" %d kali; %s' % (g, c, saran))
    for s in SAMBUNG_BAKU:
        c = len(re.findall(r"(?<![\w-])%s(?![\w-])" % re.escape(s), rendah))
        if c:
            catat(KERAS, "sambung-baku", '"%s" %d kali; pakai jadi, tapi, makanya, nah, artinya, itu' % (s, c))
    pembuka = " ".join(kal[:2])
    if SALAM.search(pembuka):
        catat(KERAS, "pembuka-salam", "dua kalimat pertama memuat salam atau pengumuman topik: " + pembuka[:80])
    for m in HIKMAH.finditer(teks):
        catat(KERAS, "hikmah", 'kalimat hikmah "%s"; tutup dengan pertanyaan terbuka dan pamit' % m.group(0))
    for m in EN_SAMBUNG.finditer(teks):
        catat(KERAS, "sambung-inggris", 'kata sambung Inggris "%s"; Inggris hanya untuk istilah' % m.group(0))
    for nomor, cuplik in struktur:
        catat(KERAS, "struktur", "baris %d berupa daftar, subjudul, atau tabel di dalam esai: %s" % (nomor, cuplik))
    if EMOJI.search(teks):
        catat(KERAS, "emoji", "ada emoji")
    if re.search(r"(?<![\w&])#[A-Za-z]\w+", teks):
        catat(KERAS, "tagar", "ada tagar di badan esai")
    if teks.count("\u2014") > 1:
        catat(KERAS, "em-dash", "%d em dash; paling banyak satu" % teks.count("\u2014"))
    if "!" in teks:
        catat(KERAS, "tanda-seru", "%d tanda seru; penekanan lewat gema dan stakato" % teks.count("!"))
    if re.search(r"\b(?:wkwk\w*|haha\w*|hehe\w*|awokwok\w*)\b", rendah):
        catat(KERAS, "tawa", "tawa tertulis; humornya kering")
    if re.search(r"\b(?:ferry irwandi|docuvlog|malaka project)\b", rendah):
        catat(KERAS, "identitas", "nama atau kanal sumber dipakai; tulis sebagai user")
    lain = "gua" if aku == "gue" else "gue"
    if not formal and re.search(r"\b%s\b" % lain, rendah) and re.search(r"\b%s\b" % aku, rendah):
        catat(KERAS, "ejaan-aku", "gue dan gua bercampur; pilih satu")
    if sapaan:
        if re.search(r"(?:^|[.?!]\s+)%s\b" % re.escape(sapaan), teks, flags=re.I | re.M):
            catat(KERAS, "sapaan-awal", 'sapaan "%s" di awal kalimat; letaknya di ujung klausa' % sapaan)
        if re.search(r"\d[\d.,]*\s*(?:persen|juta|ribu|miliar|triliun|dolar|rupiah)?\s*,?\s*%s\b" % re.escape(sapaan), teks, flags=re.I):
            catat(KERAS, "sapaan-angka", "sapaan langsung sesudah angka")

    # --- takaran ---
    med = statistics.median(panjang)
    pendek = 100.0 * sum(p <= 4 for p in panjang) / len(panjang)
    jumbo = 100.0 * sum(p > 25 for p in panjang) / len(panjang)
    lari = terpanjang = 0
    for p in panjang:
        lari = lari + 1 if p <= 4 else 0
        terpanjang = max(terpanjang, lari)
    tanya = sum(1 for k in kal if k.rstrip('"”)').endswith("?"))
    tanya_jawab = len(re.findall(r'\?["”)]*\s+(?:Ya\s+)?(?:Karena|Coba|Itulah|Kita bahas|Jawabannya)\b', re.sub(r"\s+", " ", teks)))
    awal = lambda k: len(re.findall(r"(?:^|[.?!][\"”)]*\s+)%s\b" % k, re.sub(r"\s+", " ", teks)))
    angka = len(re.findall(r"\d[\d.,]*", teks))
    ukur = {
        "kata": n,
        "kalimat": len(panjang),
        "median_kata_per_kalimat": med,
        "persen_kalimat_1_4_kata": round(pendek),
        "persen_kalimat_di_atas_25": round(jumbo, 1),
        "kalimat_terpanjang": max(panjang),
        "stakato_terpanjang": terpanjang,
        "itu": per1000(hitung(r"\bitu\b")),
        "ini": per1000(hitung(r"\bini\b")),
        "pun": per1000(hitung(r"\bpun\b")),
        "Jadi_awal": per1000(awal("Jadi")),
        "Nah_awal": per1000(awal("Nah")),
        "Tapi_awal": per1000(awal("Tapi")),
        "artinya": hitung(r"\bartinya\b"),
        "jelas": hitung(r"\bjelas\b"),
        "tanya": per1000(tanya),
        "tanya_dijawab": tanya_jawab,
        "ekor": per1000(len(EKOR.findall(teks))),
        "sapaan": per1000(hitung(r"\b%s\b" % re.escape(sapaan))) if sapaan else 0,
        "aku": per1000(hitung(r"\bsaya\b" if formal else r"\bgu[ae]\b")),
        "angka": per1000(angka),
        "semakin": hitung(r"\bsemakin\b"),
    }

    def rentang(kode, nilai, bawah, atas, pesan):
        if nilai < bawah or (atas is not None and nilai > atas):
            batas = ">= %s" % bawah if atas is None else "%s-%s" % (bawah, atas)
            catat(TINJAU, kode, "%s: %s (korpus %s)" % (pesan, nilai, batas))

    rentang("median-kalimat", med, 7, 13, "median kata per kalimat")
    rentang("kalimat-pendek", round(pendek), 10, 30, "persen kalimat berisi 1-4 kata")
    rentang("kalimat-jumbo", round(jumbo, 1), 0, 5, "persen kalimat di atas 25 kata")
    if max(panjang) > 32:
        catat(TINJAU, "kalimat-terpanjang", "ada kalimat %d kata; di korpus paling panjang 29" % max(panjang))
    if terpanjang < 3:
        catat(TINJAU, "stakato", "tidak ada stakato (3-5 kalimat berturut, tiap kalimat 1-4 kata)")
    rentang("itu", ukur["itu"], 18, 40, 'penanda topik "itu" per 1.000 kata')
    rentang("ini", ukur["ini"], 6, 25, '"ini" per 1.000 kata')
    rentang("pun", ukur["pun"], 1.5, 8, '"pun" per 1.000 kata')
    rentang("jadi", ukur["Jadi_awal"], 3, 12, '"Jadi" di awal kalimat per 1.000 kata')
    rentang("nah", ukur["Nah_awal"], 2, 8, '"Nah" di awal kalimat per 1.000 kata')
    rentang("tapi", ukur["Tapi_awal"], 2, 9, '"Tapi" di awal kalimat per 1.000 kata')
    if ukur["artinya"] < 3:
        catat(TINJAU, "artinya", '"Artinya" %d kali; minimal 3' % ukur["artinya"])
    if ukur["jelas"] < 1:
        catat(TINJAU, "jelas", '"jelas" tidak dipakai')
    rentang("tanya", ukur["tanya"], 4, 12, "pertanyaan per 1.000 kata")
    if tanya_jawab < 2:
        catat(TINJAU, "tanya-jawab", "pertanyaan yang langsung dijawab (Kenapa ...? Karena ...) hanya %d" % tanya_jawab)
    rentang("ekor", ukur["ekor"], 7, 32, "ekor partikel (ya kan, gitu, tuh, ...) per 1.000 kata")
    if sapaan:
        rentang("sapaan", ukur["sapaan"], 3, 10, 'sapaan "%s" per 1.000 kata' % sapaan)
    rentang("aku", ukur["aku"], 3, 24, "%s per 1.000 kata" % ("saya" if formal else "gue/gua"))
    rentang("angka", ukur["angka"], 7, 35, "angka per 1.000 kata")
    if ukur["semakin"] < 2:
        catat(TINJAU, "semakin", 'pola "semakin ..., maka semakin ..." tidak ada')
    if not ULANG.search(teks):
        catat(TINJAU, "penguat-ulang", 'tidak ada "sangat-sangat" atau "bener-bener"')
    tidak = hitung(r"\btidak\b")
    if tidak > len(NEGASI_CAKAP.findall(teks)) / 3.0:
        catat(TINJAU, "negasi", '"tidak" %d kali; di korpus hampir selalu nggak/enggak/gak' % tidak)
    oleh, sama = hitung(r"\boleh\b"), hitung(r"\bdi\w+(?:\s+\w+)?\s+sama\b")
    if oleh > 1 and oleh > sama:
        catat(TINJAU, "pasif-oleh", '"oleh" %d kali, "di- ... sama" %d kali' % (oleh, sama))
    if not re.search(r"\b(?:indonesia|jakarta|rupiah|di sini)\b", rendah):
        catat(TINJAU, "jembatan-indonesia", "tidak ada pembanding Indonesia")
    if not re.search(r"\b(?:bayangin|misalnya|gambarannya|contoh)\b", rendah):
        catat(TINJAU, "contoh", "tidak ada pembuka contoh (bayangin, misalnya, gambarannya)")
    ekor_teks = " ".join(kal[-5:])
    if "?" not in " ".join(kal[-8:]):
        catat(TINJAU, "penutup-tanya", "tidak ada pertanyaan terbuka di delapan kalimat terakhir (pola A); abaikan bila sengaja memakai pola B")
    if not re.search(r"\b(?:sekian|sampai jumpa)\b", ekor_teks, re.I):
        catat(TINJAU, "pamit", 'tidak ada pamit ("Sekian dari gue. Semoga ... bermanfaat ...")')
    if presentasi:
        jumlah = periksa_slide(slides, sapaan, catat)
        ukur["slide"] = jumlah
        ukur["menit_di_%d_kata" % KATA_PER_MENIT] = round(n / float(KATA_PER_MENIT), 1)
        ukur["kata_per_slide"] = round(n / float(jumlah), 1) if jumlah else 0
    return n, ukur, temuan


def main():
    ap = argparse.ArgumentParser(description="Pengecek gaya essay-style")
    ap.add_argument("berkas", nargs="+")
    ap.add_argument("--sapaan", default="coy")
    ap.add_argument("--aku", default="gue", choices=["gue", "gua", "saya"])
    ap.add_argument("--kutipan", action="store_true")
    ap.add_argument("--presentasi", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    sapaan = "" if a.sapaan.lower() in ("kosong", "none", "") else a.sapaan
    keras = 0
    semua = {}
    for jalur in a.berkas:
        n, ukur, temuan = periksa(jalur, sapaan, a.aku, a.kutipan, a.presentasi)
        semua[jalur] = {"ukur": ukur, "temuan": temuan}
        keras += sum(t["tingkat"] == KERAS for t in temuan)
        if a.json:
            continue
        print("== %s (%d kata)" % (jalur, n))
        if ukur:
            print("   " + ", ".join("%s=%s" % kv for kv in ukur.items()))
        for t in sorted(temuan, key=lambda t: t["tingkat"]):
            print("   %-6s %-18s %s" % (t["tingkat"], t["kode"], t["pesan"]))
        if not temuan:
            print("   tanpa temuan")
    if a.json:
        print(json.dumps(semua, ensure_ascii=False, indent=2))
    sys.exit(1 if keras else 0)


if __name__ == "__main__":
    main()
