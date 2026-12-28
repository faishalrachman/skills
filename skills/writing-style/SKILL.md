---
name: writing-style
description: Gaya penulisan Faishal Rachman untuk tesis, review paper, dan prosa teknis bahasa Indonesia, plus mode deteksi pola AI slop. Pakai saat menulis, menyunting, atau memeriksa draf apa pun di repo ini, terutama kolom review paper, Kelebihan/Kekurangan, dan bab tesis.
---

# Gaya penulisan

Sumber asli: `docs/thesis-law/Writing Style.md`. Aturan di bawah wajib diikuti. Gaya ini bukan gaya templat AI.

## Aturan inti
1. Frasa, bukan prosa mengalir. Satu sel = 1-3 klausa dipisah titik koma. Tanpa kalimat pembuka/penutup.
2. Buka dengan kata kerja impersonal: "Menggunakan...", "Membuat...", "Membandingkan...".
3. Sebut artefak teknis apa adanya, kapitalisasi asli paper: `Legal-Onto`, `Triplets, Triplets+Text`, `(Algorithm 2)`.
4. Istilah Inggris tetap mentah, diselipkan di klausa: "source yang related ke question". Di `docs/thesis-law/` tegak, kecuali `proposal/` dan `thesis/` (LaTeX, makro `\en{}`) yang miring sesuai Thesis Guideline. Di tugas kuliah dan dokumen Indonesia lain dimiringkan (lihat "Prosa tugas kuliah").
5. Setiap angka dan klaim diberi konteks: diukur apa, pada data/tugas apa. Tanpa angka menggantung.
6. Desimal pakai titik (`82.6%`). Rentang pakai tanda hubung tanpa spasi (`72-83%`).

## Pemarkar yang dipertahankan
- Kontras tegas: "bukan sekedar...", "bukan ... melainkan ...".
- Hedge hemat: "cukup", "bisa jadi", "intinya".
- Hindari "untuk bukan hanya ..., namun ..."; tulis langsung.
- Tanpa kapitalisasi di tengah kalimat ("halusinasi dan bias", bukan "Halusinasi dan Bias").

## Kelebihan / Kekurangan
- Penilaian metodologis langsung, bukan ringkasan isi.
- Boleh menilai kelayakan alat/metrik.
- Jangan sebut kejujuran atau keterbukaan penulis sebagai kelebihan.

## Kolom Masalah
- Masalah riset atau keterbatasan yang diklaim paper, bukan tujuannya.
- Cari kalimat "...masih terbatas", "...belum diuji", "...gagal pada...".

## Format teknis
- Frontmatter boleh tanpa tanda kutip kalau nilainya tidak mengandung `:` atau `#`.
- Sel kosong dibiarkan kosong.
- Tanpa rujukan halaman `(hlm. ...)`.
- Konsisten ejaan (`yurisdiksi`, `description`, `sebagainya`).
- Akhiri dengan wikilink PDF bila relevan: `[[nama-file.pdf]]`.

## Templat sel
- **Masalah**: keterbatasan yang diklaim paper, konteks penuh.
- **Metode**: Menggunakan/Membuat ...; artefak teknis; angka kunci.
- **Data**: nama dataset apa adanya, ukuran, asal.
- **Hasil**: angka + apa yang diukur + pada tugas/korpus apa.
- **Kelebihan**: penilaian metodologis.
- **Kekurangan**: penilaian metodologis.

## Mode deteksi AI slop (dari no-ai-slop)
Daftar pola yang lebih lengkap, aturan istilah CS, dan persona ada di skill `humanizer-cs`. Kalau bentrok, aturan di file ini menang.

Dipakai saat diminta mengaudit draf, bukan menulis ulang. Sebut tiap pola, kutip barisnya, beri perbaikan singkat. Jangan skor, jangan menebak apakah AI yang menulis.

Kata yang dibuang: delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, tapestry, realm, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, harness, ever-evolving. Versi Indonesia padanannya: "hiruk pikuk", "lanskap", "krusial", "signifikan" bila kosong.

Frasa kosong: "perlu dicatat bahwa", "pada akhirnya", "dalam hal", "dalam era", "di era digital", "mari kita", "perlu diketahui".

Pola yang dipotong:
- Binary contrast: "bukan X, melainkan Y" bila Y bisa langsung ditulis.
- Pembuka: "Perlu diingat", "Yang perlu digarisbawahi", "Pertanyaannya adalah".
- Faux-insight: "yang sering terlewat", "yang jarang disadari".
- Colon reveal: "Hasilnya: ..." sebagai drama.
- Superficial analysis: klausa "-ing" yang pura-pura menjelaskan, di Indonesia "menyoroti", "menegaskan", "mencerminkan".
- Importance puffery: "menjadi tonggak", "memainkan peran vital", "menegaskan posisi".
- Weasel attribution: "para ahli sepakat", "banyak studi menunjukkan". Sebut sumber atau buang klaimnya.
- Synonym cycling: istilah yang sama dirotasi demi gaya. Ulang saja.
- Ringkasan penutup: "Secara keseluruhan", "Kesimpulannya". Akhiri dengan poin konkret terakhir.
- Em dash: maksimal satu per dokumen (dari AGENTS.MD). Di tesis, lebih baik titik atau koma.
- Emoji, bold di tengah kalimat, dan header untuk bagian dua kalimat.

Tes portabilitas: kalimat yang bisa pindah ke subjek lain tanpa berubah adalah filler. Ganti dengan fakta, angka, mekanisme, atau konsekuensi.

## Prosa tugas kuliah dan rencana penelitian
Acuan: `semester-1/metodologi-riset/Tugas 19 Nov/Identifikasi Rencana Penelitian Tesis.md` versi 2026-12-17. Bentuknya prosa paragraf, bukan sel frasa, tetapi aturan inti 3, 5, dan 6 tetap berlaku.

Istilah:
- Istilah CS Inggris dan dimiringkan, tanpa tanda kutip: *query*, *retrieval*, *benchmark*, *baseline*, *ground truth*, *text enrichment*, *graph traversal*, *top-10*. Imbuhan tegak: me-*retrieve*, di-*parse*, *query*-nya.
- Tegak: nama diri dan metrik (Indo-Law, BM25, GraphRAG, Provision Recall@10, nDCG@10, Full Path Recovery), akronim (LLM, URI), identifier dalam backtick.
- Kata yang sudah Indonesia tetap Indonesia: korpus, sampel, metrik, sitasi, hipotesis, anotasi, graf, sirkular, deterministik, leksikal, keterbatasan, Daftar Pustaka. Istilah hukum (pasal, ayat, putusan, pertimbangan hukum) tidak diterjemahkan.
- Verba Indonesia bila ada: disaring, dikeluarkan, dinormalisasi, diturunkan, diacak, tercakup. Bentuk di-*term* hanya untuk verba tanpa padanan umum (me-*retrieve*, di-*parse*, di-*reify*).
- Predikat tidak boleh kata sifat Inggris: "terkontrol", "dapat direproduksi", bukan "controlled", "reproducible".
- Satu konsep satu istilah, termasuk di label diagram.

Struktur:
- Label tebal di awal paragraf untuk subbagian pendek: "**Masalah.**", "**Normalisasi.**", "***Research gap*.**". Tidak ada label tanpa format yang terbaca seperti kalimat terpotong.
- Tanpa kalimat pengumuman jumlah ("ada tiga", "Tujuannya empat"); daftar bernomor sudah menunjukkan jumlah. Angka di kalimat hanya bila membawa informasi ("Tujuh sistem dibandingkan").
- Tanpa kalimat meta pembuka ("Dokumen ini memetakan...") dan tanpa tabel isi yang mengulang judul bagian.
- Istilah teknis yang belum umum didefinisikan dulu, baru dinamai: jelaskan bendanya, lalu "disebut *natural supervision*".

Alur masalah:
1. Mulai dari masalah praktisi yang bersumber (*experience survey*, dengan nama dan peran narasumber).
2. Turunkan ke satu pertanyaan yang bisa diuji.
3. Jelaskan kenapa cara yang ada belum menjawabnya, lewat mekanisme, bukan klaim umum.
4. Sambungkan ke *research gap* dengan satu kalimat jembatan.

Fakta:
- Setiap klaim tentang paper atau dunia luar diberi rujukan [n]. Tanpa rujukan, persempit klaimnya ke sumber yang ditelaah ("dua penelitian atas Indo-Law yang ditelaah") atau buang.
- Generalisasi tanpa sumber dibuang: "umumnya", "biasanya", "belum ada sistem yang...".
- Yang belum diketahui ditulis "belum diketahui" atau "ditetapkan sebelum eksperimen", tidak diisi tebakan.
- Angka hitungan sendiri mengikuti Living Document; jangan dibulatkan.
- Hindari penyambung "jadi" beruntun; pecah kalimat atau pakai "sehingga" sekali-sekali.

Trace sumber (proposal, tesis, slide):
- Setiap angka dan klaim dari paper dicek ke naskah asli di `docs/thesis-law/Papers/` dengan `pdftotext`, lalu dicatat di `docs/thesis-law/proposal/TRACE.md`: klaim, file, halaman PDF, teks asli.
- Paper yang PDF-nya tidak ada di repo tidak dipakai untuk klaim berangka. Kalau tetap dirujuk sebagai metode, tulis di TRACE bagian "belum bisa di-trace".
- Di slide, setiap sitasi disertai kutipan teks asli dan halaman PDF (makro `\asli{}`).
- Catatan review dan Mini Proposal bukan sumber akhir; angka di dalamnya dicek ulang ke naskah.

Uji akhir (simulasi penguji):
- Baca sebagai penguji: cari mismatch masalah dan ukuran, RQ dan hipotesis dan tabel *baseline* yang tidak sejalan, hipotesis tanpa pembanding atau uji, alasan teknis yang salah, dan kontradiksi antar-bagian.
- Jawab sebagai mahasiswa hanya dari sumber di repo. Celah yang tidak bisa dijawab masuk Keterbatasan, bukan dikarang.
- Keputusan desain baru yang muncul dari simulasi dicatat sebagai entri K-NN, tidak diselipkan diam-diam.

## Alur
1. Baca draf utuh.
2. Identifikasi poin inti dan ciri suara penulis yang harus dijaga.
3. Mode edit: suntingan minimum. Mode deteksi: laporan temuan, berhenti.
4. Cek hasil terhadap aturan di atas.

## Istilah baku
- "ground truth", bukan "gold": "ground-truth label", "pasal ground truth", "ground truth lebih dari satu pasal". Berlaku di tesis dan tugas kuliah.
