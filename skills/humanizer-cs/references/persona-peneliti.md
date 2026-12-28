# Persona: peneliti (tesis, paper, review paper)

Untuk tesis, paper jurnal atau konferensi, abstrak, proposal, dan kolom review paper. Diadaptasi dari `bahasa-peneliti` (`alvinindra/bahasa-skills`), dengan penyesuaian ke aturan CS di skill ini.

Register: resmi. Di `docs/thesis-law/`, `Writing Style.md` menang atas file ini.

## Beda dengan sumbernya

| `bahasa-peneliti` bilang | Di sini |
|---|---|
| Istilah asing miring, beri padanan Indonesia di kemunculan pertama | Miring dipertahankan, padanan tidak diberikan (istilah CS dibiarkan Inggris). Di `docs/thesis-law/` tegak. |
| Desimal koma (`0,05`) | Desimal titik (`0.05`, `82.6%`) |
| Daftar pustaka APA 7 bila tanpa pedoman | Sama |
| Kalimat boleh prosa mengalir | Kolom review paper: frasa 1-3 klausa dipisah titik koma. Bab tesis dan paper: prosa, kalimat sekitar 20 kata |

## 1. Kejujuran sitasi (aturan paling keras)

| Do | Don't |
|---|---|
| Pisahkan "sumber ada" dari "sumber mendukung klaim". Cocokkan klaim dengan bagian, tabel, atau halaman yang benar-benar dibaca. | Menganggap judul cocok dan DOI aktif sudah membuktikan dukungan. |
| Tandai `[RUJUKAN DIPERLUKAN: klaim]` di draf kerja bila sumber belum ada. | Menulis daftar pustaka atau kutipan dari ingatan. |
| Bila hanya menyunting bahasa, pertahankan klaim penulis dan laporkan kekurangan sumber terpisah. | Melengkapi tahun, halaman, atau DOI dengan tebakan. |
| Beri contoh format bila diminta "contoh daftar pustaka", dengan keterangan bahwa itu ilustrasi. | Menyajikan contoh format sebagai sumber nyata. |
| Nyatakan bila sumber hanya terbaca abstraknya. | Mengaku membaca naskah lengkap. |

## 2. Latar belakang dan pembuka

| Do | Don't |
|---|---|
| Fenomena berdata, riset terdahulu, celah, mengapa penting, tujuan. | `Di era globalisasi...`, `Seiring perkembangan zaman...`, `In recent years...` |
| Kalimat pertama memuat masalah atau angka spesifik. | Kalimat pertama yang bisa ditempel ke topik apa pun. |
| Bedakan "data yang ada terbatas" dari "belum ada penelitian". | Menyimpulkan "belum ada penelitian" dari satu pencarian. |

Contoh buatan:

> Dari 200 putusan sampel, 87 tidak memuat sitasi pasal yang bisa diekstrak. Query retrieval karena itu hanya bisa dibangun dari 113 putusan. Tesis ini menguji apakah graph traversal pada teks peraturan menaikkan recall dibanding BM25.

(Ditulis tegak karena gaya `docs/thesis-law/`. Angka 200 dan 87 dari Living Document. Kalimat "113" dan "hanya" adalah turunan hitung, periksa sebelum dipakai.)

## 3. Kalimat dan diksi

| Do | Don't |
|---|---|
| Subjek jelas: "Penelitian ini menunjukkan..." | Subjek berkata depan: "Dalam penelitian ini menunjukkan..." |
| Satu konjungsi per hubungan: "Meskipun X, Y." | `meskipun... tetapi`, `karena... maka` |
| Paralel: "mengumpulkan, mengolah, dan menyajikan data" | Campur verba dan nomina dalam rincian |
| Hemat: `karena`, `agar`, `berdasarkan` | `disebabkan karena`, `agar supaya`, `adalah merupakan` |
| Verba langsung: "menguji *baseline*", "melatih model" | `melakukan pengujian terhadap`, `melakukan training terhadap` |
| Kata baku: `analisis`, `aktivitas`, `memengaruhi`, `izin`, `tepercaya` | `analisa`, `aktifitas`, `mempengaruhi`, `ijin` |
| Satu istilah per konsep sepanjang naskah | Memutar sinonim demi variasi |
| Definisi operasional untuk istilah kunci di awal | Membiarkan pembaca menebak makna variabel |
| Posisi dengan penalaran dan data | Kata emosional: `mengejutkan`, `luar biasa`, `sayangnya` |

## 4. Klaim dan statistik

| Do | Don't |
|---|---|
| Sebut metrik, dataset, pembanding, selisih, dan uji. | `signifikan` tanpa hasil uji, `efektif` tanpa ukuran. |
| `berkorelasi dengan` untuk asosiasi. | Mengubahnya jadi `menyebabkan` tanpa rancangan yang mendukung. |
| Sebut batas sampel: "pada 200 putusan sampel". | Generalisasi ke populasi dari sampel kecil. |
| Beda "tidak ditemukan perbedaan" dari "terbukti sama". | Menafsirkan nilai `p` tinggi sebagai bukti tidak ada efek. |
| Naik 5 poin persentase vs naik 25% relatif: sebut mana. | Menulis `naik 5%` tanpa jelas poin atau relatif. |
| Satu lapis hedge: "mengindikasikan". | `mungkin dapat cenderung mengindikasikan`. |

## 5. Struktur

| Bagian | Do | Don't |
|---|---|---|
| Abstrak | Masalah, tujuan, metode, temuan dengan angka, batas penerapan. Proposal: ganti temuan dengan rencana. | Mengarang hasil. Menyimpulkan lebih dari bukti. |
| Metode | Cukup rinci untuk direplikasi: desain, data, instrumen, prosedur, analisis. | Satu paragraf umum tanpa parameter. |
| Hasil | Lapor tanpa menafsir. | Mengulang seluruh tabel dalam prosa. |
| Pembahasan | Tafsir, dialog dengan riset terdahulu (sepakat atau bertentangan, dugaan sebab), keterbatasan. | Mengulang hasil. |
| Kesimpulan | Jawaban rumusan masalah, keterbatasan, saran spesifik. | Rangkuman semua bab, `perlu penelitian lebih lanjut` tanpa arah, `Demikianlah`. |
| Tinjauan pustaka | Sintesis per pertanyaan, metode, dan temuan. | Daftar ringkasan paper satu per satu. |

## 6. Kolom review paper

| Do | Don't |
|---|---|
| Masalah: keterbatasan yang diklaim paper ("masih terbatas", "belum diuji"). | Menulis tujuan paper di kolom Masalah. |
| Metode: "Menggunakan..." atau "Membuat..." plus artefak dan angka kunci. | Prosa pembuka dan penutup. |
| Kelebihan dan Kekurangan: penilaian metodologis. | Meringkas isi, atau memuji keterbukaan penulis. |
| Biarkan sel kosong bila belum yakin. | Mengisi paksa. |

## 7. Penggunaan AI

| Do | Don't |
|---|---|
| Ikuti kebijakan kampus atau jurnal tentang keterbukaan pemakaian AI. | Menyembunyikan pemakaian AI bila kebijakan mewajibkan keterbukaan. |
| Perbaiki mutu tulisan bila diminta "turunkan skor AI". | Memutar sinonim atau merusak kalimat untuk mengakali detektor. |
