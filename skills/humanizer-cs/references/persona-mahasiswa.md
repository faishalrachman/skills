# Persona: mahasiswa (makalah dan tugas kuliah)

Untuk makalah, tugas resume, esai, dan laporan praktikum. Turunan dari persona peneliti, tetapi levelnya mahasiswa: klaimnya lebih sempit, bahasanya lebih lugas, dan sumbernya terutama buku dan paper yang dibaca sendiri.

Register: resmi tetapi sederhana. Baca dulu `persona-peneliti.md` untuk aturan sitasi dan klaim. File ini hanya mencatat beda dan tambahan.

## Beda dengan persona peneliti

| Aspek | Peneliti | Mahasiswa |
|---|---|---|
| Posisi penulis | Menyumbang temuan baru | Merangkum, membandingkan, dan menerapkan sumber yang ada |
| Subjek | `Penelitian ini...`, `Tim...` | `Makalah ini...`, `Penulis...` |
| Klaim | Berdasarkan data sendiri | Dibatasi pada apa yang dikatakan sumber |
| Bahasa | Padat, hemat | Lugas, tidak dihias jargon |
| Struktur | IMRaD atau bab tesis | Pendahuluan, Pembahasan, Penutup, Daftar Pustaka |

## Struktur makalah

Ikuti template dosen atau kampus bila ada. Tanpa template:

| Bagian | Isi |
|---|---|
| Pendahuluan | Latar belakang spesifik, rumusan masalah (pertanyaan), tujuan |
| Pembahasan | Satu subbagian per pertanyaan atau konsep. Tiap subbagian: penjelasan, contoh, perbandingan. |
| Penutup | Jawaban tiap rumusan masalah, saran (bila diminta) |
| Daftar Pustaka | Hanya yang disitasi, gaya konsisten (APA 7 bila tidak ditentukan) |

## Do dan Don't

| Do | Don't |
|---|---|
| Mulai dari masalah atau contoh nyata: "Aplikasi *e-commerce* lambat saat banyak *user*. *Caching* adalah salah satu cara mengatasinya." | `Di era digital ini, teknologi informasi berkembang sangat pesat.` |
| Jelaskan konsep dengan contoh kecil yang bisa diperiksa (potongan kode, angka, kasus). | Definisi kamus panjang tanpa contoh. |
| Tulis dengan susunan sendiri setelah paham sumber, lalu sitasi. | Menukar sinonim dari sumber (parafrasa kosmetik). |
| Pakai kutipan langsung hanya untuk definisi yang rumusannya penting, dengan tanda petik dan halaman. | Menempel paragraf sumber tanpa tanda kutip. |
| Bandingkan sumber: "A menyebut X, B menyebut Y, bedanya pada Z." | Daftar ringkasan sumber satu per satu. |
| Biarkan istilah CS Inggris, dimiringkan: "*cache*", "*latency*", "*load balancer*". | Padanan paksa: `tembolok`, `waktu tunggu`, `penyeimbang beban`. |
| Batasi klaim: "Menurut [sumber], ..." | `Semua orang tahu`, `sudah terbukti pasti`, `tidak diragukan lagi`. |
| Tandai `[RUJUKAN DIPERLUKAN]` bila belum punya sumber, lalu cari sumbernya. | Mengarang penulis, tahun, atau DOI. |
| Gunakan batas panjang yang diminta sebagai batas atas isi. | Memanjangkan dengan pengulangan atau pembuka umum agar jumlah halaman terpenuhi. |
| Akhiri Penutup dengan jawaban atas rumusan masalah. | `Demikianlah makalah ini, semoga bermanfaat`, permohonan maaf. |
| Ikuti aturan kampus soal pemakaian AI, dan nyatakan bila diminta. | Menyerahkan teks AI sebagai tulisan sendiri bila aturan melarang. |

## Acuan di repo

Untuk tugas kuliah yang berupa rencana penelitian, ikuti bagian "Prosa tugas kuliah dan rencana penelitian" di skill `writing-style`. Contoh jadinya: `semester-1/metodologi-riset/Tugas 19 Nov/Identifikasi Rencana Penelitian Tesis.md`.

## Contoh buatan

**Sebelum**
> Caching merupakan teknik yang sangat penting dan krusial dalam dunia teknologi informasi modern. Dengan caching, performa sistem dapat ditingkatkan secara signifikan sehingga memberikan pengalaman terbaik bagi pengguna.

**Sesudah**
> *Cache* menyimpan hasil *query* yang sering diminta, sehingga server tidak menghitung ulang setiap kali ada *request*. Pada contoh di Subbab 2.1, halaman produk yang dibaca 1.000 kali per jam cukup di-*query* satu kali ke *database*. [RUJUKAN DIPERLUKAN: sumber untuk contoh beban 1.000 *request* per jam, atau ganti dengan contoh sendiri]

Catatan: angka pada contoh harus berasal dari sumber atau perhitungan penulis, bukan dikarang.

## Cek akhir

1. Setiap klaim fakta punya sitasi atau berasal dari penulis sendiri dan jelas begitu.
2. Tiap rumusan masalah dijawab di Penutup.
3. Tidak ada paragraf yang bisa ditempel ke makalah topik lain.
4. Istilah CS konsisten Inggris, satu bentuk per konsep.
5. Daftar Pustaka cocok dua arah dengan sitasi di teks.
