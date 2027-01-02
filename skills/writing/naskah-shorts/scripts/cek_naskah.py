#!/usr/bin/env python3
"""Pengecek naskah-shorts. Python 3.8+, stdlib. Naskahnya tidak diubah.

Pemakaian: cek_naskah.py [opsi] berkas.md
           cek_naskah.py --cari 'pola regex' URL [URL ...]
--cari   : buka tiap URL, cetak kalimat yang cocok dengan polanya. Salin dari sini untuk kutipan asli.
--nomor  : cetak kalimat bernomor untuk mengisi tabel Referensi, lalu berhenti.
--buka   : buka tiap URL di tabel Referensi dan cocokkan kutipannya dengan isi halaman.
--narasi : periksa gayanya saja, tanpa tabel Referensi (untuk draf).
--cue    : cetak naskah bertanda waktu, satu baris per kalimat, lalu berhenti.
--pola   : rantai, pemanasan, atau proyek. Bawaan ditebak dari kalimat pertama.
--durasi : target detik. Tanpa ini dipakai rentang durasi sumber untuk pola itu.
--kpm    : kata per menit narator (sumber: 128-140, rerata 136).
--json   : keluaran JSON.

Narasi adalah teks sebelum garis "---", "Pola:", atau judul "Referensi". Judul, cue [00:00],
dan penanda seperti [musik] dibuang. Kalau berkasnya tabel storyboard, yang dibaca kolom "Narasi".

Referensi: tiap nomor kalimat harus muncul di tabel Referensi (klaim) atau di baris "Cerita:".
Tiap baris tabel harus punya URL (atau "bahan user: ...") dan kutipan asli dalam tanda kutip.
Angka bersatuan butuh dua halaman berbeda, kecuali takaran yang semuanya dari satu resep.

KERAS : perbaiki. TINJAU: di luar rentang sumber, putuskan dari konteks.
Rentang diukur dari tiga naskah di bagian Contoh pada SKILL.md. Keluar dengan kode 1 bila ada KERAS.
"""
import argparse
import concurrent.futures
import hashlib
import html
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

KERAS, TINJAU = "KERAS", "TINJAU"
SIMPANAN = os.path.join(os.path.expanduser("~"), ".cache", "cek-naskah")  # halaman web, berlaku sejam
DURASI = {"rantai": (80, 115), "pemanasan": (35, 60), "proyek": (110, 165)}

GANTI = "saya|aku|gue|gw|lu|lo|elo|anda|kalian|kami"  # "gua" tidak ikut: bisa berarti goa
NEGASI = "tidak|nggak|ngga|gak|ga|tak"
BAKU = {
    "sehingga": "jadi, atau kalimat baru", "namun": "tapi", "tetapi": "tapi", "oleh karena itu": "jadi",
    "dengan demikian": "jadi", "selain itu": "terus", "merupakan": "buang", "adalah": "buang",
    "yaitu": "koma", "yakni": "koma", "tersebut": "-nya", "agar": "biar", "sangat": "banget",
    "sebuah": "buang", "secara": "buang", "menggunakan": "pakai", "melakukan": "kata kerjanya langsung",
    "seperti": "kayak", "jika": "kalau", "hanya": "cuma", "sudah": "udah",
}
LONGGAR = {"untuk": "buat atau biar", "dengan": "sama atau pakai", "karena": "biar, atau pecah jadi dua kalimat",
           "ketika": "pas", "saat": "pas", "setelah": "begitu atau terus", "akan": "buang", "supaya": "biar"}
ABSTRAK = ("efisien|efisiensi|optimal|maksimal|teknologi|sistem|proses|inovasi|inovatif|solusi|kualitas|canggih|"
           "modern|signifikan|stabil|stabilitas|performa|fungsi|berfungsi|konsep|prinsip|metode|luar biasa|menakjubkan")
BUKAN_ME = {"menang", "mesti", "memang", "mending", "merem", "melek", "mepet", "mewek", "meleng", "mesen", "merah", "meja", "mesin"}
PEMBUKA = re.compile(r"\b(?:halo|hallo|hai|hei|hey|guys|gaes|gais|tahukah|tau (?:enggak|nggak|gak)|tahu (?:enggak|nggak|gak)|"
                     r"pernah (?:enggak|nggak|gak)|pernah(?:kah)?|bayang(?:in|kan)|di video ini|video kali ini|kali ini|"
                     r"selamat datang|balik lagi|kenalin)\b", re.I)
PENUTUP = re.compile(r"\b(?:like|subscribe|follow|share|jangan lupa|kesimpulannya|semoga bermanfaat|sampai jumpa|"
                     r"itulah|dari sini kita|terima kasih)\b", re.I)
LABEL = re.compile(r"^\s*\**(?:hook|cta|intro|outro|scene|adegan|visual|narator|narasi|vo|voice ?over|babak|penutup|pembuka)\b[^.?!]{0,30}:", re.I)
PENGISI = re.compile(r"\b(?:nah|jadi gini|gini loh|bayangin|ya kan|gitu loh|guys|gaes|wkwk\w*|haha\w*|hehe\w*)\b", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
SELAMAT = re.compile(r"\bselamat,? (?:sekarang )?kamu\b", re.I)
ANGKA = re.compile(r"(?:\d[\d.,]*|\b(?:se(?:tengah|puluh|belas|ratus|ribu|juta)|satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|"
                   r"belas|puluh|ratus|(?:ribu|juta|miliar|triliun)(?:an)?))\s+(?:meter|senti\w*|mili\w*|kilo\w*|gram|ton|liter|derajat|"
                   r"persen|detik|menit|jam|hari|minggu|bulan|tahun|abad|volt|watt|orang)\b", re.I)
TAG = re.compile(r"""<(?:"[^"]*"|'[^']*'|[^'">])*>""")  # ">" di dalam atribut tidak memutus tag
URL = re.compile(r"https?://(?:[^\s()<>\[\]|]|\([^\s()<>\[\]|]*\))+")  # tanda kurung di dalam URL ikut terbaca


def narasi(teks):
    teks = re.sub(r"\A---\n.*?\n---\n", "", teks, flags=re.S)
    baris, kolom, label = [], None, []
    for b in teks.split("\n"):
        s = b.strip().lstrip(">").strip()
        if re.match(r"(?:\**pola\**\s*:|(?:#+\s*)?\**referensi\b)", s, re.I):
            break
        if re.match(r"-{3,}$", s):
            if len(pecah(" ".join(baris))) >= 4:
                break
            continue
        if s.startswith("```") or re.match(r"(?:#{1,6}\s|\**judul\**\s*:)", s, re.I):
            continue
        if s.startswith("|"):
            sel = [x.strip() for x in s.strip("|").split("|")]
            if kolom is None:
                kolom = next((i for i, x in enumerate(sel) if "narasi" in x.lower()), 0)
                baris = []  # teks pengantar sebelum tabel bukan narasi
                continue
            if set("".join(sel)) <= set("-: "):
                continue
            s = sel[kolom] if kolom < len(sel) else ""
        elif kolom is not None:
            if s:
                break  # tabelnya sudah habis
            continue
        if LABEL.match(s):
            label.append(s[:50])
        s = re.sub(r"\[[^\]]*\]", " ", s)
        baris.append(re.sub(r"[*_`]", "", s).strip())
    return baris, label


def pecah(teks):
    rata = re.sub(r"\s+", " ", teks).strip()
    return [k for k in re.split(r'(?<=[.?!])["”)]*\s+', rata) if re.search(r"\w", k)]


def kata(s):
    return re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:[.,\-'][A-Za-zÀ-ÿ0-9]+)*", s)


def tebak(kal):
    awal = kal[0].lower() if kal else ""
    if not re.match(r"kalau kamu\b", awal):
        return "rantai"
    return "pemanasan" if "selamat" in awal else "proyek"


def nomor_kalimat(s):
    """"1-3, 7" menjadi {1, 2, 3, 7}."""
    keluar = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-\u2013]\s*(\d+))?", s):
        keluar.update(range(int(a), int(b or a) + 1))
    return keluar


def baca_referensi(teks):
    """Kembalikan (baris klaim, nomor cerita, nomor hitungan). Baris klaim None bila tidak ada bagiannya."""
    m = re.search(r"^\s*(?:#+\s*)?\**referensi\b.*$", teks, re.I | re.M)
    if not m:
        return None, set(), set()
    klaim, cerita, hitungan = [], set(), set()
    for b in teks[m.end():].split("\n"):
        s = b.strip()
        c = re.match(r"\**cerita\b[^:]*:\**\s*(.*)", s, re.I)
        h = re.match(r"\**hitungan\b[^:]*:\**\s*kalimat ([^=]+)=", s, re.I)
        if c:
            cerita |= nomor_kalimat(c.group(1))
        elif h:
            hitungan |= nomor_kalimat(h.group(1))
        elif s.startswith("|"):
            sel = [x.strip() for x in s.strip("|").split("|")]
            if re.match(r"[\d\s,\u2013-]+$", sel[0]) and re.search(r"\d", sel[0]):
                sisa = " ".join(sel[1:])
                klaim.append({
                    "nomor": nomor_kalimat(sel[0]), "teks": " ".join(sel[1:2]),
                    "url": [u.rstrip(".,;") for u in URL.findall(sisa)],
                    "user": bool(re.search(r"\bbahan user\b", sisa, re.I)),
                    "kutipan": re.findall(r'["\u201c]([^"\u201c\u201d]{12,})["\u201d]', " ".join(sel[2:]))})
    return klaim, cerita, hitungan


def periksa_referensi(teks, kal, pola, catat):
    klaim, cerita, hitungan = baca_referensi(teks)
    if klaim is None:
        catat(KERAS, "referensi", "tidak ada bagian Referensi; naskah tanpa sumber tidak diserahkan")
        return
    semua = set(range(1, len(kal) + 1))
    berklaim = set().union(*[k["nomor"] for k in klaim]) if klaim else set()
    for k in klaim:
        no = ", ".join(map(str, sorted(k["nomor"])))
        if not k["url"] and not k["user"]:
            catat(KERAS, "referensi", "klaim kalimat %s tanpa URL" % no)
        if not k["kutipan"]:
            catat(KERAS, "referensi", "klaim kalimat %s tanpa kutipan asli" % no)
        for q in k["kutipan"]:
            if len(kata(q)) < 5:
                catat(TINJAU, "referensi", 'kutipan kalimat %s terlalu pendek buat jadi bukti: "%s"' % (no, q))
    for i in sorted(semua - berklaim - cerita):
        catat(KERAS, "referensi", "kalimat %d belum berstatus klaim atau cerita: %s" % (i, kal[i - 1][:60]))
    lebih = (berklaim | cerita) - semua
    if lebih:
        catat(KERAS, "referensi", "nomor kalimat di luar naskah: %s" % ", ".join(map(str, sorted(lebih))))
    rawan = re.compile(r"\d|\b(?:ter\w+ di dunia|ternyata|rahasianya|juta|miliar|triliun\w*|ribu\w*|persen|derajat)\b", re.I)
    berangka = {i: set().union(*[k["url"] for k in klaim if i in k["nomor"]])
                for i in sorted(berklaim & semua) if i > 2 and ANGKA.search(kal[i - 1])  # dua kalimat pembuka: waktu cerita
                and not any(k["user"] for k in klaim if i in k["nomor"])}
    satu_resep = pola == "pemanasan" and berangka and set.intersection(*berangka.values())
    for i, halaman in berangka.items():
        if len(halaman) < 2 and not satu_resep:
            catat(TINJAU, "angka", "kalimat %d memuat angka dari satu halaman; cocokkan ke halaman kedua: %s" % (i, kal[i - 1][:60]))
    for i in sorted((cerita & semua) - berklaim - hitungan):
        if rawan.search(kal[i - 1]):
            catat(TINJAU, "cerita", "kalimat %d ditandai cerita tapi memuat angka atau kejutan: %s" % (i, kal[i - 1][:60]))


def rata(s):
    s = html.unescape(s).lower()
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-"), ("\u2212", "-"), ("\xa0", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", re.sub(r"\s+([.,;:)])", r"\1", s)).strip()


def pangkat(m):
    """Catatan kaki dibuang, pangkat jadi ^ (2^128), sisanya tetap (24th). Pangkat yang hilang mengubah angka."""
    depan, atribut = m.group(1), m.group(2)
    isi = html.unescape(TAG.sub("", m.group(3))).strip()
    if "[" in isi or re.search(r"reference|noprint", atribut):
        return depan
    if not re.match(r"[-+\u2212]?\d", isi):
        return depan + isi
    nomor_catatan = re.search(r"[^\W\d]$|[.,;:!?\"\u201d]$", depan) and not re.search(r"(?:^|[\d\s/])(?:[kcmn]?m|ft|s)$", depan)
    return depan if nomor_catatan else depan + "^" + isi


def ambil(url):
    """Isi halaman tanpa tag, satu paragraf per baris. Disimpan sejam supaya situsnya tidak dihantam berulang."""
    simpan = os.path.join(SIMPANAN, hashlib.sha1(("2 " + url).encode()).hexdigest())
    if os.path.exists(simpan) and time.time() - os.path.getmtime(simpan) < 3600:
        return open(simpan, encoding="utf-8").read()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; cek-naskah)"})
    for coba in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if "pdf" in r.headers.get("Content-Type", ""):
                    raise ValueError("PDF, cocokkan manual")
                isi = r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or coba == 2:
                raise
            tunggu = e.headers.get("Retry-After") or ""
            time.sleep(min(int(tunggu) if tunggu.isdigit() else 5 * (coba + 1), 20))
    isi = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", isi)
    isi = re.sub(r"(?is)([^\s<>]*)<sup\b([^>]*)>(.*?)</sup>", pangkat, isi)
    isi = re.sub(r"(?i)<(?:br|/p|/li|/td|/h\d|/div)[^>]*>", "\n", re.sub(r"\s+", " ", isi))
    isi = html.unescape(TAG.sub("", isi))
    isi = "\n".join(x for x in (re.sub(r"\s+", " ", b).strip() for b in isi.split("\n")) if x)
    try:
        os.makedirs(SIMPANAN, exist_ok=True)
        with open(simpan, "w", encoding="utf-8") as f:
            f.write(isi)
    except OSError:
        pass  # tanpa simpanan pun tetap jalan
    return isi


def ambil_semua(urls):
    """{url: isi atau Exception}. Situs berbeda dibuka bersamaan, situs yang sama satu per satu dengan jeda."""
    per_situs = {}
    for u in dict.fromkeys(urls):
        per_situs.setdefault(urllib.parse.urlsplit(u).netloc, []).append(u)

    def satu_situs(daftar):
        hasil = {}
        for i, u in enumerate(daftar):
            if i:
                time.sleep(1)
            try:
                hasil[u] = ambil(u)
            except Exception as e:
                hasil[u] = e
        return hasil

    for berkas in os.scandir(SIMPANAN) if os.path.isdir(SIMPANAN) else ():
        if time.time() - berkas.stat().st_mtime > 3600:
            os.remove(berkas.path)
    semua = {}
    if per_situs:
        with concurrent.futures.ThreadPoolExecutor(min(8, len(per_situs))) as kolam:
            for hasil in kolam.map(satu_situs, per_situs.values()):
                semua.update(hasil)
    return semua


def cari_kalimat(pola, urls):
    """Cetak kalimat yang cocok dari tiap halaman. Kembalikan jumlah halaman yang tidak terbuka."""
    rx, gagal = re.compile(pola, re.I), 0
    for u, isi in ambil_semua(urls).items():
        print("== " + u)
        if not isinstance(isi, str):
            gagal += 1
            print("   TIDAK TERBUKA: %s" % str(isi)[:90])
            continue
        ada = [k for b in isi.split("\n") for k in re.split(r"(?<=[.?!])\s+(?=[^a-z])", b) if rx.search(k) and len(kata(k)) >= 5]
        for k in list(dict.fromkeys(ada))[:25]:
            print("   - " + k[:600])
        if not ada:
            print("   tidak ada kalimat yang cocok")
        elif len(set(ada)) > 25:
            print("   ... %d kalimat lagi, persempit polanya" % (len(set(ada)) - 25))
    return gagal


def buka(teks):
    """Cocokkan tiap kutipan dengan halamannya. Kembalikan jumlah yang tidak cocok atau tidak terbuka."""
    klaim = baca_referensi(teks)[0] or []
    halaman = {u: rata(h) if isinstance(h, str) else h
               for u, h in ambil_semua([u for k in klaim for u in k["url"]]).items()}
    gagal = 0
    for k in klaim:
        no = ", ".join(map(str, sorted(k["nomor"])))
        teks_hal = [h for h in (halaman[u] for u in k["url"]) if isinstance(h, str)]
        for q in k["kutipan"]:
            potong = [p for p in (rata(x) for x in re.split(r"\.\.\.|\u2026|\[[^\]]*\]", q)) if len(p) > 3]
            if any(all(p.rstrip(".") in h for p in potong) for h in teks_hal):
                status = "COCOK"
            else:
                gagal += 1
                status = "TIDAK KETEMU" if teks_hal else "TIDAK TERBUKA"
            print("   %-13s kalimat %s: %s" % (status, no, q[:70]))
    for u, h in halaman.items():
        if not isinstance(h, str):
            print("   gagal dibuka: %s (%s)" % (u, str(h)[:80]))
    return gagal


def periksa(teks, pola=None, durasi=None, kpm=136.0, referensi=True):
    baris, label = narasi(teks)
    isi = "\n".join(baris)
    kal = pecah(isi)
    temuan = []

    def catat(tingkat, kode, pesan):
        temuan.append({"tingkat": tingkat, "kode": kode, "pesan": pesan})

    if len(kal) < 4:
        catat(KERAS, "kosong", "narasi kurang dari empat kalimat")
        return {}, temuan, kal
    pola = pola or tebak(kal)
    low = re.sub(r"\s+", " ", isi.lower())
    pj = [len(kata(k)) for k in kal]
    n = sum(pj)
    detik = n * 60.0 / kpm

    def cari(pola_rx, sumber=low):
        return re.findall(r"(?<![\w-])(?:%s)(?![\w-])" % pola_rx, sumber)

    def per100(x):
        return round(100.0 * x / n, 1)

    # --- KERAS ---
    for w in sorted(set(cari(GANTI))):
        catat(KERAS, "kata-ganti", '"%s"; pelakunya "kamu", naratornya tidak menyebut diri' % w)
    for w in sorted(set(cari(NEGASI))):
        catat(KERAS, "negasi", '"%s"; satu ejaan, "enggak"' % w)
    bantu = "harus|bisa|akan|mulai|perlu|tinggal|langsung|udah|juga|lalu|terus|cuma|malah|mau|bakal"
    for w in re.findall(r"\bkamu (?:(?:%s) )*(me\w{3,})" % bantu, low):
        if w not in BUKAN_ME:
            catat(KERAS, "kamu-me", '"kamu ... %s"; sesudah kamu pakai kata kerja telanjang (pasang, bukan memasang)' % w)
    for w, ganti in BAKU.items():
        c = len(cari(re.escape(w)))
        if c:
            catat(KERAS, "baku", '"%s" %d kali; ganti: %s' % (w, c, ganti))
    m = PEMBUKA.search(" ".join(kal[:2]))
    if m:
        catat(KERAS, "pembuka", '"%s" di pembuka; mulai langsung dari kejadian' % m.group(0))
    if kal[0].endswith("?"):
        catat(KERAS, "pembuka", "kalimat pertama berupa pertanyaan; mulai dari keadaan atau aksi kamu")
    for m in PENUTUP.finditer(" ".join(kal[-4:])):
        catat(KERAS, "penutup", '"%s" di penutup; ajakannya cuma satu, komen' % m.group(0))
    sel = [i for i, k in enumerate(kal) if SELAMAT.search(k)]
    if not sel or sel[-1] < len(kal) * 0.6:
        catat(KERAS, "selamat", 'tidak ada "Selamat, kamu ..." di bagian akhir')
    if pola == "pemanasan" and (not sel or sel[0] != 0):
        catat(KERAS, "selamat", 'pola pemanasan dibuka "Kalau kamu ..., selamat kamu berhasil ..."')
    if isi.count("!") > 1 or re.search(r"selamat\s*!", low):
        catat(KERAS, "seru", "tanda seru %d; paling banyak satu, sesudah tiruan bunyi, tidak di Selamat" % isi.count("!"))
    for s in label:
        catat(KERAS, "label", "label produksi di dalam narasi: " + s)
    for b in baris:
        if re.match(r"(?:[-*+]\s|\d+[.)]\s)", b):
            catat(KERAS, "daftar", "narasi berupa daftar: " + b[:50])
            break
    if EMOJI.search(isi) or re.search(r"(?<!\w)#[A-Za-z]\w+", isi) or "\u2014" in isi:
        catat(KERAS, "tanda", "ada emoji, tagar, atau em dash")

    if referensi:
        periksa_referensi(teks, kal, pola, catat)

    # --- TINJAU ---
    for w, ganti in LONGGAR.items():
        c = len(cari(w))
        if c > (1 if w == "karena" else 0):
            catat(TINJAU, "baku", '"%s" %d kali, di sumber 0; ganti: %s' % (w, c, ganti))
    for w in sorted(set(cari(ABSTRAK))):
        catat(TINJAU, "abstrak", '"%s" tidak bisa digambar; tulis yang kelihatan' % w)
    for w in sorted(set(x.lower() for x in PENGISI.findall(isi))):
        catat(TINJAU, "pengisi", '"%s", di sumber 0' % w)
    for w in ("ternyata", "rahasianya"):
        c = sum(bool(re.match(w + r"\b", k, re.I)) for k in kal)
        if c > 1:
            catat(TINJAU, "kejutan", '"%s" membuka %d kalimat; paling banyak satu' % (w, c))
    if pj[0] > 17:
        catat(TINJAU, "panjang", "kalimat pembuka %d kata; di sumber 12-17" % pj[0])
    for k, p in list(zip(kal, pj))[1:]:
        if p > 15:
            catat(TINJAU, "panjang", "%d kata, pecah: %s" % (p, k[:70]))
    med = statistics.median(pj)
    if not 5 <= med <= 9:
        catat(TINJAU, "median", "median %s kata per kalimat; di sumber 6-8" % med)
    kamu, nya = per100(len(cari("kamu"))), per100(len(re.findall(r"\b\w{2,}nya\b", low)))
    if not 3.5 <= kamu <= 7.5:
        catat(TINJAU, "kamu", '"kamu" %s per 100 kata; di sumber 4,0-5,6' % kamu)
    if not 4.5 <= nya <= 14:
        catat(TINJAU, "nya", '"-nya" %s per 100 kata; di sumber 6,4-12,1' % nya)
    kayak = len(cari("kayak"))
    if per100(kayak) > 1.6:
        catat(TINJAU, "kayak", '"kayak" %d kali; di sumber 0-4 per naskah' % kayak)
    tanya = [k for k in kal[:-2] if k.endswith("?")]
    if len(tanya) > {"rantai": 0, "pemanasan": 1, "proyek": 4}[pola]:
        catat(TINJAU, "tanya", "%d pertanyaan di badan; di sumber rantai 0, pemanasan 1, proyek 3" % len(tanya))
    if len(re.findall(r"\d[\d.,]*", isi)) > 5:
        catat(TINJAU, "angka", "lebih dari lima angka; di sumber 0-3")
    if re.search(r"\d\s*(?:m|km|cm|mm|kg|g|l|ml|°c|%)(?![\w])", low):
        catat(TINJAU, "satuan", "satuan disingkat; tulis utuh (meter, persen) karena dibacakan")
    jadi = [k for k in kal if re.match(r"jadi\b", k, re.I)]
    if pola == "rantai":
        if len(jadi) < max(3, round(detik / 16.0)):
            catat(TINJAU, "rantai", '%d kalimat "Jadi ..."; satu per 7-10 detik rantai' % len(jadi))
        m = re.search(r"kamu (?:udah|berhasil) (?:bikin|membuat) ([a-z][a-z\- ]{2,40})", low)
        if m and sel:
            nama = m.group(1).split()[0]
            sebelum = " ".join(kal[:sel[-1]]).lower()
            if re.search(r"\b%s(?:mu|nya)?\b" % re.escape(nama), sebelum):
                catat(TINJAU, "nama-bocor", '"%s" disebut sebelum "Selamat"; tahan namanya' % nama)
    kerja = [m.group(1).lower() for m in (re.match(r"jadi (?:\w+ )?(?:\w+ )?kamu (\w+)", k, re.I) for k in jadi) if m]
    for w in sorted(set(kerja)):
        if len(kerja) >= 4 and kerja.count(w) > len(kerja) * 0.5:
            catat(TINJAU, "kata-kerja", '"Jadi kamu %s" %d dari %d; di sumber paling banyak separuh' % (w, kerja.count(w), len(kerja)))
    if pola != "pemanasan" and not re.search(r"\bkomen\b", " ".join(kal[-2:]), re.I):
        catat(TINJAU, "cta", "dua kalimat terakhir tidak memuat ajakan komen")
    bawah, atas = (durasi * 0.9, durasi * 1.1) if durasi else DURASI[pola]
    if not bawah <= detik <= atas:
        catat(TINJAU, "durasi", "sekitar %d detik; sasaran %d-%d" % (round(detik), bawah, atas))

    ukur = {"pola": pola, "kata": n, "detik": round(detik), "kalimat": len(kal), "median": med,
            "terpanjang": max(pj), "kamu_per100": kamu, "nya_per100": nya, "jadi": len(jadi)}
    return ukur, temuan, kal


def main():
    ap = argparse.ArgumentParser(description="Pengecek naskah-shorts")
    ap.add_argument("berkas", nargs="+", help="satu berkas naskah, atau daftar URL untuk --cari")
    ap.add_argument("--cari", metavar="POLA")
    ap.add_argument("--pola", choices=sorted(DURASI))
    ap.add_argument("--durasi", type=float)
    ap.add_argument("--kpm", type=float, default=136.0)
    ap.add_argument("--nomor", action="store_true")
    ap.add_argument("--buka", action="store_true")
    ap.add_argument("--narasi", action="store_true")
    ap.add_argument("--cue", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.cari:
        sys.exit(1 if cari_kalimat(a.cari, a.berkas) else 0)
    teks = open(a.berkas[0], encoding="utf-8").read()
    if a.buka:
        sys.exit(1 if buka(teks) else 0)
    ukur, temuan, kal = periksa(teks, a.pola, a.durasi, a.kpm, not a.narasi)
    if a.nomor:
        for i, k in enumerate(kal, 1):
            print("%2d  %s" % (i, k))
        return
    if a.cue:
        lewat = 0
        for k in kal:
            d = int(lewat * 60.0 / a.kpm)
            print("[%02d:%02d] %s" % (d // 60, d % 60, k))
            lewat += len(kata(k))
        return
    if a.json:
        print(json.dumps({"ukur": ukur, "temuan": temuan}, ensure_ascii=False, indent=2))
    else:
        print("== %s" % a.berkas[0])
        if ukur:
            print("   " + ", ".join("%s=%s" % kv for kv in ukur.items()))
        for t in sorted(temuan, key=lambda t: t["tingkat"]):
            print("   %-6s %-11s %s" % (t["tingkat"], t["kode"], t["pesan"]))
        if not temuan:
            print("   tanpa temuan")
    sys.exit(1 if any(t["tingkat"] == KERAS for t in temuan) else 0)


if __name__ == "__main__":
    main()
