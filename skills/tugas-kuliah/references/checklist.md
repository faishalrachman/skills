# Ceklis Do/Don't untuk makalah dan slide

Diturunkan dari audit proposal tesis (2026-12-18) terhadap `humanizer-cs/references/*`, `writing-style`, `docs/thesis-law/Writing Style.md`, dan `docs/thesis-law/AGENTS.MD`. Kolom "Mesin" berarti `scripts/cek-tugas.py` menangkapnya. Sisanya dibaca manusia.

## Struktur dan isi

| Aturan | Mesin |
|---|---|
| Kalimat pertama latar belakang memuat masalah atau angka spesifik. Tanpa "di era", "dewasa ini", "seiring perkembangan". | ya |
| Tanpa kalimat meta pembuka ("Bab ini memuat…", "Bagian ini akan membahas…"). Mulai dari isi. | ya |
| Tanpa kalimat pengumuman jumlah ("ada tiga celah"). Daftar bernomor sudah menunjukkan jumlah. Angka hanya bila membawa informasi ("tujuh sistem dibandingkan"). | ya |
| Istilah teknis didefinisikan dulu, baru dinamai. Akronim dikembangkan dalam Inggris di kemunculan pertama. | tidak |
| Satu konsep, satu istilah. Jangan memutar sinonim (disitasi/dikutip/dirujuk). | tidak |
| Klaim performa memuat metrik, dataset, pembanding, selisih, dan uji. `signifikan` hanya dengan uji. Tanpa angka, tulis `[isi: ...]`. | sebagian |
| Klaim "belum ada penelitian" dibatasi ke sumber yang ditelaah ("pada 12 penelitian yang ditelaah"). Bedakan "data terbatas" dari "belum ada". | tidak |
| Yang belum diketahui ditulis "belum diketahui", bukan ditebak. Generalisasi tanpa sumber ("umumnya", "sering", "lazim") dibuang atau diberi angka. | tidak |
| Tinjauan pustaka berupa sintesis per pertanyaan. Tabel ringkasan paper sesudah sintesis, bukan pengganti. | tidak |
| Abstrak proposal berisi rencana, bukan temuan. Kesimpulan menjawab pertanyaan, menyebut keterbatasan, memberi saran spesifik. | tidak |
| Tanpa klaim yang sumbernya belum dibaca. Tulis `[RUJUKAN DIPERLUKAN: klaim]`. | sebagian |

## Kalimat

| Aturan | Mesin |
|---|---|
| Kontras "bukan X, melainkan Y" hanya bila mencegah salah tafsir. Kalau Y bisa ditulis langsung, tulis Y. | ya |
| Tanpa titik dua pengumuman ("Hasilnya: …"), tanya jawab sendiri, fragmen dramatis. | tidak |
| Tanpa triad dan pasangan refleks yang tidak membawa informasi. Kontribusi tidak dipaksa tiga. | tidak |
| Bentuk kalimat yang sama tidak muncul tiga kali ("Celah ini menjadi dasar…"). | tidak |
| Kalimat sekitar 20 kata. Di atas 35 kata dipecah. | ya |
| Verba langsung: "menguji baseline", bukan "melakukan pengujian terhadap baseline". Tanpa "di mana" relatif, "dapat dilihat bahwa", `berfungsi sebagai`. | sebagian |
| Rujukan jelas: ganti `hal ini`, `tersebut`, `-nya` beruntun dengan bendanya. | tidak |
| Kata inflasi dibuang: krusial, komprehensif, inovatif, solusi, memanfaatkan, holistik, mutakhir, canggih, sangat. Jangan menukar dengan vital/esensial. | ya |
| Em dash maksimal satu per dokumen. Tanpa emoji dan tanda seru. | ya (cek.py) |
| Label tebal di awal paragraf hanya untuk subbagian pendek yang tidak mengulang isi. | tidak |

## Istilah dan format

| Aturan | Mesin |
|---|---|
| Istilah CS tetap Inggris. Dilarang: unduh, unggah, berkas (jadi file), tautan, peramban, galat, tembolok, peladen, basis data, himpunan data, jaringan saraf tiruan, pembelajaran mesin. Kata yang sudah Indonesia tetap (data, model, sistem, korpus, metrik, sitasi, hipotesis, graf, anotasi). | ya |
| Imbuhan: `di-parse`, `me-retrieve`, `query-nya`. Tanpa `-kan/-i` pada kata Inggris, tanpa `ber-` pada kata Inggris, tanpa plural Inggris dalam klausa Indonesia. | sebagian |
| Dokumen Indonesia: istilah Inggris miring (`\en{}`), nama diri, akronim, dan kode tegak. Slide dan naskah lisan: tegak. Satu perlakuan per istilah. | tidak |
| `ground truth`, bukan `gold`. | ya |
| Desimal titik (`82.6%`), rentang hubung tanpa spasi (`72-83%`), persen rapat, satu gaya pemisah ribuan per dokumen. | tidak |
| Lowercase untuk istilah umum, kapital asli untuk nama (BM25, nDCG@10). | tidak |

## Trace sumber

| Aturan | Mesin |
|---|---|
| Setiap angka dan klaim dari paper dicek ke naskah asli dengan `pdftotext` dan dicatat di `TRACE.md`: klaim, file, halaman PDF, teks asli. | tidak |
| Paper tanpa PDF di repo tidak dipakai untuk klaim berangka. Kalau dirujuk sebagai metode, tulis di TRACE bagian "belum bisa di-trace". | tidak |
| Angka hitungan sendiri punya skrip dan data. | tidak |
| Setiap kunci sitasi ada di `.bib`. | ya |
| Catatan review dan ringkasan lama bukan sumber akhir. Cek ke naskah. | tidak |

## Slide

| Aturan | Mesin |
|---|---|
| Satu ide per slide. Lebih dari 5 butir dipecah atau diganti gambar. | ya |
| Judul slide berupa pernyataan, bukan topik ("Pendahuluan", "Hasil") dan bukan pertanyaan. | ya |
| Setiap slide bersitasi memuat `\asli{teks asli}{sumber, hlm. PDF n}`. | ya |
| Angka presisi ada di slide. Diagram skema ditandai "skema, bukan data". | tidak |
| Alur lima babak (lihat `alur-cerita.md`). Penutup memuat satu langkah konkret. Bukan "Kesimpulannya" atau "Terima kasih" sebagai satu-satunya penutup. | tidak |
| Tanpa overfull: build tanpa teks terpotong, cek visual dengan `pdftoppm` dan `montage`. | sebagian (`--build`) |

## Jangan menukar slop dengan slop

Menghapus em dash tidak boleh melahirkan titik dua pengumuman. Menghapus "bukan sekadar" tidak boleh melahirkan "X. Bukan Y." Bentuk apa pun yang muncul tiga kali terbaca sebagai pola. Jangan menyisipkan typo atau slang, jangan menambah fakta, angka, nama, atau sitasi yang tidak ada di sumber.
