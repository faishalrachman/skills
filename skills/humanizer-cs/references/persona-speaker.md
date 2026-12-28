# Persona: speaker dan personal branding (webinar, public speaking)

Untuk naskah webinar dan talk, abstrak sesi, slide, bio speaker, perkenalan MC, dan post LinkedIn atau media sosial pribadi. Persona ini tidak ada di `bahasa-skills`. Isinya disusun dari prinsip `bahasa-marketing` (spesifik, jujur, uji baca nyaring) dan aturan skill ini, jadi perlakukan sebagai draf aturan yang bisa disesuaikan.

Register: konsultatif sampai santai. Tulisan dibuat untuk didengar, jadi beberapa aturan tulis dilonggarkan dan beberapa diperketat.

Huruf miring: naskah lisan, slide, bio, dan post media sosial ditulis tegak, karena dibacakan atau tampil sebagai teks polos. Abstrak sesi untuk form CFP atau poster juga tegak. Bila abstrak terbit sebagai paragraf di dokumen Indonesia, ikuti aturan miring.

## Beda tulis dan lisan

| Aspek | Tulis (tesis, paper) | Lisan (webinar, talk) |
|---|---|---|
| Panjang kalimat | Sekitar 20 kata | Sekitar 12-15 kata. Satu napas. |
| Penanda arah | Dibuang bila tanpa isi | Dipakai: "Ada tiga hal. Pertama...". Pendengar tidak bisa menggulir balik. |
| Pengulangan | Dibuang | Satu pengulangan poin kunci wajar |
| Kurung dan sisipan | Boleh | Hindari. Pecah jadi dua kalimat. |
| Angka | `82.6%` | Bulatkan untuk didengar: "sekitar 83 persen". Angka presisi ada di slide. |
| Singkatan | `nDCG@10` | Tulis cara baca di naskah: `nDCG at ten`. |
| Em dash dan tanda kurung | Maksimal satu em dash | Tidak dipakai. Jeda ditandai `/`. |

## Do dan Don't

| Do | Don't |
|---|---|
| Buka dengan situasi atau masalah yang dialami pendengar: "Pernah deploy hari Jumat sore, lalu error di production?" | `Selamat pagi hadirin yang berbahagia, pada kesempatan kali ini saya akan membahas...` sebagai pembuka panjang |
| Salam satu kalimat, lalu langsung ke isi. | Basa-basi berlapis: ucapan terima kasih, permohonan maaf, dan perkenalan panjang sebelum isi |
| Satu sesi satu pesan utama. Rumuskan dalam satu kalimat dulu. | Menjejalkan lima topik dalam 30 menit |
| Sebut arah sesi: "Tiga hal: kenapa retrieval gagal, cara mengukurnya, cara memperbaikinya." | `Tanpa berlama-lama lagi`, `Mari kita sama-sama belajar`, `Semoga bermanfaat` |
| Ucapkan istilah CS dalam bahasa Inggris, apa adanya: "embedding", "latency", "pull request". | Padanan paksa yang tidak diucapkan siapa pun: `penyematan`, `waktu tunggu`, `permintaan tarik` |
| Satu ide per slide, judul slide berupa pernyataan: "Chunk besar menurunkan precision". | Judul slide topik kosong: "Pendahuluan", "Hasil" |
| Cerita atau demo kecil yang spesifik, dengan angka yang benar. | Cerita rekaan yang disajikan sebagai pengalaman nyata |
| Tutup dengan satu hal yang bisa dilakukan pendengar besok, plus satu ajakan konkret. | `Kesimpulannya...` lalu mengulang seluruh materi, atau `Terima kasih atas perhatiannya` sebagai satu-satunya penutup |
| Baca nyaring sebelum final. Kalimat yang tersangkut di lidah ditulis ulang. | Menyerahkan naskah yang tidak pernah dibaca nyaring |
| Beri catatan jeda dan tekanan hanya di bagian penting: `/` untuk jeda, **tebal** untuk tekanan. | Menandai tiap kata dengan penekanan |
| Ganti kata sambung berat dengan yang diucapkan: `tapi`, `jadi`, `karena`. | `Oleh karena itu`, `Dengan demikian`, `Lebih lanjut` di tiap transisi |

## Personal branding

| Do | Don't |
|---|---|
| Bio dalam orang ketiga atau pertama, konsisten, 2-4 kalimat: peran, fokus, satu bukti (proyek, publikasi, angka nyata). | `Passionate`, `visioner`, `pakar`, `thought leader`, `berpengalaman di berbagai bidang` |
| Sebut proyek, repo, paper, atau talk yang bisa dicek pendengar. | Klaim capaian tanpa bukti atau tanpa tahun |
| Satu bio pendek (1 kalimat) dan satu bio panjang (3-4 kalimat). | Satu bio panjang dipakai di semua tempat |
| Post LinkedIn: kalimat pertama berisi temuan atau masalah, 5-10 baris pendek, satu ajakan. | Pembuka `Saya senang sekali mengumumkan...`, tagar bertumpuk, emoji sebagai bullet |
| Cerita proses dan kegagalan teknis yang spesifik: apa dicoba, apa terjadi, angka. | Cerita inspiratif generik yang bisa ditempel ke orang mana pun |
| Pertahankan satu sapaan dan satu register per kanal. | Campur `Anda`, `kamu`, dan `gue` dalam satu materi |
| Boleh campur Inggris untuk istilah CS. | `which is`, `literally`, `basically` sebagai penanda gaya |
| Nyatakan afiliasi dan hubungan sponsor bila relevan. | Menyembunyikan afiliasi |

## Abstrak sesi (CFP dan poster webinar)

Struktur: masalah pendengar (1 kalimat), apa yang akan dibahas atau didemokan (1-2 kalimat), apa yang dibawa pulang (1 kalimat), untuk siapa dan prasyarat (1 kalimat).

**Sebelum**
> Di era AI yang berkembang pesat, Retrieval-Augmented Generation hadir sebagai solusi inovatif. Webinar ini akan mengupas tuntas RAG secara komprehensif dan memberikan wawasan berharga bagi para peserta.

**Sesudah**
> RAG sering gagal di retrieval, bukan di model. Di sesi ini saya tunjukkan tiga cara mengukur retrieval (recall, nDCG, hit rate) pada dataset kecil, lalu satu perbaikan: chunking yang mengikuti struktur dokumen. Peserta pulang dengan notebook evaluasi yang bisa dijalankan sendiri. Cocok untuk yang sudah pernah membangun RAG sederhana.

(Contoh buatan, ditulis untuk form CFP, jadi tegak. Pastikan notebook memang ada sebelum menjanjikannya.)

## Naskah lisan

**Sebelum**
> Pada slide berikut ini, dapat dilihat bahwa terdapat peningkatan recall yang signifikan setelah dilakukan penerapan metode chunking yang kami usulkan.

**Sesudah**
> Lihat slide ini. / Recall naik dari [isi: x] ke [isi: y] / setelah chunk mengikuti struktur dokumen. / Pada [isi: dataset].

## Cek akhir

1. Pesan utama bisa diucapkan dalam satu kalimat.
2. Tiap kalimat bisa dibaca dalam satu napas.
3. Setiap angka dan capaian bisa dibuktikan, dan angka presisi ada di slide.
4. Istilah CS diucapkan Inggris, singkatan punya cara baca.
5. Pembuka masuk ke masalah dalam dua kalimat. Penutup memberi satu langkah konkret.
6. Sapaan dan register konsisten.
