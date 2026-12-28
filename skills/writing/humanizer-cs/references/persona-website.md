# Persona: website (copywriting)

Untuk copy halaman: beranda, landing page, produk, pricing, tentang kami, portfolio, FAQ, 404, dan microcopy. Diadaptasi dari `bahasa-website` dan `bahasa-marketing` (`alvinindra/bahasa-skills`). Aturan Etika Pariwara Indonesia dan prinsip "spesifik dan jujur" dipertahankan. Aturan istilah dibalik menjadi CS as-is, dengan satu pengecualian berdasarkan audiens.

Huruf miring: headline, label, tombol, dan microcopy ditulis tegak. Paragraf prosa panjang (tentang kami, blog, studi kasus) mengikuti aturan miring dokumen Indonesia, satu perlakuan per situs.

## Keputusan pertama: siapa pembacanya

| Audiens | Istilah dan label antarmuka |
|---|---|
| Developer, engineer, peneliti, komunitas tech | Inggris: `Sign in`, `Upload`, `Settings`, `Error`, `repo`, `API key`, `deploy` |
| Pengguna umum, UMKM, pembaca non-teknis | Label antarmuka Indonesia (`Masuk`, `Daftar`, `Unggah`, `Kata sandi`) seperti di `bahasa-website`. Istilah CS yang memang dibahas tetap Inggris. |

Pilih satu pendekatan per produk dan pakai di semua layar. Campuran `Login` di satu layar dan `Masuk` di layar lain lebih buruk daripada pilihan mana pun.

## Do dan Don't umum

| Do | Don't |
|---|---|
| Headline: hasil + pembatas (waktu, harga, untuk siapa), sekitar 10 kata. | `Solusi digital terbaik untuk bisnis Anda`, `Selamat datang di website kami` |
| Uji kompetitor: kalau logo diganti pesaing dan kalimat tetap cocok, tulis ulang. | Copy yang cocok untuk semua produk |
| Jual manfaat yang bisa dijelaskan, dari fitur yang ada. | Mengubah `RAM 8 GB` menjadi `buka 20 tab tanpa macet` tanpa pengujian |
| Satu sapaan per materi (`kamu`, `Anda`, atau tanpa sapaan). | `Tingkatkan bisnis Anda... yuk daftar, kamu bisa mulai gratis` |
| Satu CTA utama dengan label hasil: `Coba gratis 14 hari`, `Lihat demo 2 menit`. | `Klik di sini`, `OK`, tiga CTA bersaing |
| Bukti dekat klaim: angka, repo, benchmark, testimoni bernama, bila memang ada. | Angka, logo klien, atau testimoni rekaan |
| Urgensi hanya yang nyata (tenggat dan kuota yang benar). | `Buruan sebelum kehabisan!` tanpa dasar |
| Jawab keberatan umum langsung: harga, keamanan data, migrasi. | Mengubur info penting (harga, refund) hanya di FAQ |
| Jembatan langsung: sebut produk dan tindakannya. | `Kini hadir sebagai solusi...`, `Tak perlu pusing lagi`, `Bayangkan jika Anda...` |
| Baca nyaring baris pertama. Kalau terdengar seperti slogan rakitan, tulis ulang. | Hook yang janjinya tidak dipenuhi isi |
| Variasikan sudut, bukan fakta, bila diminta beberapa versi. | Versi yang beda tenggat, syarat, atau harga |

## Klaim dan etika (EPI)

| Do | Don't |
|---|---|
| Sebut kategori, periode, dan sumber untuk `terlaris`, `nomor satu`, `paling cepat`. Tanpa bukti, tulis fakta produk saja. | Superlatif tanpa survei atau benchmark yang bisa diperiksa |
| Untuk performa: metrik, kondisi uji, pembanding. "p95 latency 120 ms pada 1.000 request/detik di [isi: spesifikasi]". | `blazing-fast`, `lightning fast`, `enterprise-grade`, `scalable` tanpa angka |
| Tulis biaya dan syarat nyata di dekat kata `gratis`. | `Gratis` padahal ada biaya wajib lain |
| `hingga 70%` tetap `hingga 70%`. | Mengubahnya jadi `70% untuk semua produk` |
| Hasil yang terdokumentasi dan batas penerapannya. | Janji hasil pasti untuk semua pengguna |

## Per halaman

| Halaman | Do | Don't |
|---|---|---|
| Beranda atau landing | H1 manfaat, subheadline untuk siapa dan bagaimana, CTA primer, bukti, keberatan, CTA penutup. | `Kami adalah perusahaan yang bergerak di bidang...` sebagai H1 |
| Portfolio | Proyek dengan peran, stack, dan hasil terukur: "Memangkas waktu build dari 14 ke 6 menit". | `Passionate developer yang berdedikasi`, daftar skill tanpa konteks |
| Produk atau layanan | Nama, satu kalimat posisi, spesifikasi dalam tabel, manfaat dalam prosa pendek, harga jujur. | `Hubungi kami untuk harga` pada produk yang bukan enterprise |
| Pricing | Nama paket deskriptif ("Untuk tim kecil"), satuan jujur ("per user per bulan, ditagih tahunan"). | Nama paket gaya `Titanium`, atau menyamarkan penagihan tahunan |
| Tentang kami | Tahun, siapa, kenapa, angka perjalanan, aturan kerja dengan contoh perilaku. | `Berkomitmen memberikan solusi terbaik dengan profesionalisme dan integritas` |
| FAQ | Pertanyaan nyata dari tiket atau chat, jawaban di kalimat pertama. | FAQ untuk menjejalkan kata kunci |
| 404 | Akui halaman tidak ada, beri jalan pulang (beranda, cari, tautan populer). | Humor tanpa jalan keluar |
| Error dan microcopy | Apa yang terjadi, lalu cara memperbaiki, tanpa menyalahkan. | `Error 422: Unprocessable Entity` telanjang, atau `Anda salah memasukkan data` |

## Contoh buatan

Produk fiktif: library untuk memuat graph dari file RDF, audiens developer.

**Sebelum**
> 🚀 Welcome to FastGraph! The ultimate, blazing-fast solution that seamlessly empowers you to unlock the full potential of your graph data. Get started in just 3 easy steps!

**Sesudah**
> Muat file RDF jadi graph di Python dengan satu perintah.
> `pip install fastgraph` lalu `fastgraph load data.ttl`.
> [isi: hasil benchmark, misal waktu muat file 1 GB di hardware tertentu dibanding rdflib]

Produk fiktif: aplikasi kasir, audiens UMKM (label antarmuka Indonesia).

**Sebelum**
> Selamat datang di website kami. Kami adalah perusahaan yang bergerak di bidang teknologi informasi yang berkomitmen memberikan solusi terbaik.

**Sesudah**
> Aplikasi kasir untuk warung dan kafe kecil. Catat penjualan, stok, dan laba dari satu ponsel.

Microcopy error, developer:

> Sebelum: `Terjadi kesalahan. Silakan coba lagi.`
> Sesudah: `Upload gagal: file lebih dari 5 MB. Kecilkan file, lalu upload lagi.`

## Cek akhir

1. Audiens dan pendekatan istilah sudah dipilih dan konsisten di semua layar.
2. Headline lolos uji kompetitor.
3. Satu sapaan, satu CTA utama per halaman.
4. Setiap angka, logo, dan testimoni ada di brief atau sumber.
5. Setiap superlatif dan klaim performa punya bukti yang bisa disebut.
6. Tidak ada jembatan robotik, pengandaian mengawang, atau urgensi palsu.
7. Teks masih jelas saat dipotong (tombol sempit, notifikasi satu baris).
