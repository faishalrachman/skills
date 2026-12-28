---
name: essay-style
description: Menulis esai penjelasan bergaya Docuvlog Ferry Irwandi (video esai 2020), dengan satu pertanyaan "kok bisa?", fakta baku diselingi tafsir cakap gue-lu, rantai sebab-akibat, analogi Indonesia, angka konkret, humor kering. Pakai saat user memanggil /essay-style, atau meminta esai, naskah video, post, utas, atau presentasi (slide dan naskah ucapan) "gaya Ferry Irwandi", "gaya Docuvlog", "gaya esai beliau", juga saat mengalihgayakan atau mengaudit draf ke gaya itu. Sapaan, panjang, medium, dan audiens bisa diatur lewat argumen. Bukan untuk naskah tesis, review paper, atau makalah.
argument-hint: "<topik atau path draf> [sapaan=coy|bro|kosong|...] [medium=esai|video|post|utas|presentasi] [durasi=10] [audiens=umum|kelas|formal] [panjang=800] [mode=tulis|alih|audit] [aku=gue|gua|saya]"
---

# Essay style (gaya Docuvlog)

Argumen pemanggilan: `$ARGUMENTS`

Meniru cara bercerita dua video Docuvlog Ferry Irwandi: "Ketika ekonomi USA hancur karena KPR" dan "Penjelasan sistem pemilu Amerika". Yang ditiru adalah gaya: susunan babak, bentuk kalimat, kosakata, takaran partikel, humor. Yang tidak ditiru: identitas beliau, angka di sumber, dan salah ucap.

Sebelum menulis, baca `references/korpus.md` utuh. Aturan di bawah adalah ringkasan. Rinciannya di `references/anatomi.md` dan `references/suara.md`.

## Parameter

Dibaca dari argumen pemanggilan atau dari pesan user. Yang tidak disebut memakai nilai bawaan, tanpa bertanya.

| Parameter | Bawaan | Nilai | Catatan |
|---|---|---|---|
| `sapaan` | `coy` | kata apa pun, atau `kosong` | Sapaan di ujung klausa. Di subtitle sumber tertulis "Pak" dan "Boy", kata aslinya tidak bisa dipastikan, jadi user yang menentukan. `kosong`: tanpa sapaan sama sekali. |
| `aku` | `gue` | `gue`, `gua`, `saya` | Satu ejaan per tulisan. `saya` hanya untuk presentasi dengan `audiens=kelas` atau `formal`. |
| `panjang` | 800 | jumlah kata | Sumber: 855 dan 982 kata. |
| `medium` | `esai` | `video`, `esai`, `post`, `utas`, `presentasi` | Lihat "Bentuk per medium" di `references/anatomi.md`. Untuk `presentasi` baca `references/presentasi.md`. |
| `durasi` | 10 | menit | Hanya `medium=presentasi`. Menentukan jumlah kata ucapan (130 kata per menit) dan jumlah slide. |
| `audiens` | `umum` | `umum`, `kelas`, `formal` | Hanya `medium=presentasi`. `kelas` dan `formal` mengganti gue dan lu dengan saya dan kita, sapaan bawaan jadi `teman-teman` atau kosong. |
| `mode` | `tulis` | `tulis`, `alih`, `audit` | Lihat Mode. Argumen berupa path draf tanpa `mode=` dibaca sebagai `alih`. |
| `pamit` | `Sekian dari gue.` | kalimat | Nama kanal atau seri milik user boleh dimasukkan di sini. |

Contoh: `/essay-style kenapa rupiah melemah sapaan=bro panjang=600 medium=post`.

Contoh presentasi: `/essay-style cara kerja binary search medium=presentasi durasi=10 audiens=kelas`.

## Kapan dipakai, kapan tidak

| Pakai | Jangan pakai |
|---|---|
| Esai penjelasan untuk pembaca umum: ekonomi, politik, sejarah, teknologi, hukum | Apa pun di `docs/thesis-law/`, proposal, tesis, review paper |
| Naskah video esai, post panjang, utas | Naskah makalah tugas kuliah (pakai `tugas-kuliah`) |
| Presentasi: susunan slide dan naskah ucapan, termasuk presentasi kuliah | Teks slide di `docs/thesis-law/` (ikut `writing-style`; skill ini hanya mengatur ucapannya) |
| Mengalihgayakan draf baku ke gaya ini | Dokumentasi, README, email kerja (pakai `humanizer-cs`) |

Untuk presentasi tugas riset, proposal, atau sidang, skill ini bekerja bersama `tugas-kuliah`: urutan slide, template, dan trace sumber dari sana, naskah ucapan dan teknik bercerita dari sini. Rinciannya di `references/presentasi.md`.

Urutan bila aturan bentrok: permintaan user di sesi ini, lalu skill ini, lalu `humanizer-cs` dan `writing-style`. Beberapa hal yang di dua skill itu dianggap slop justru ciri gaya ini dan dipertahankan: pertanyaan yang dijawab sendiri, "sangat-sangat", "jelas", "Semoga ... bermanfaat" di pamit, desimal koma. Yang tetap berlaku dari repo: em dash paling banyak satu, tanpa emoji, tanpa tanda seru.

## Identitas dan fakta

| Do | Don't |
|---|---|
| Tulis sebagai user. Kredensial dan anekdot di babak 3 diambil dari fakta user yang ada di repo atau diberikan di sesi. | Menulis seolah-olah Ferry Irwandi, memakai nama beliau, "Docuvlog", atau anekdot beliau (bokap dosen hukum tata negara, latar ekonomi dan keuangan). |
| Kalau anekdot pribadi tidak tersedia, pakai babak 3 versi pendek, atau beri slot `[isi: anekdot pribadi tentang ...]`. | Mengarang masa kecil, pekerjaan, atau pengalaman user. |
| Ambil angka dari bahan user atau sumber yang dibuka di sesi ini. | Mengambil angka dari `korpus.md`, atau dari ingatan tanpa tanda. |
| Angka yang belum terverifikasi ditulis `[cek: ...]` di tempatnya. | Membulatkan atau mengganti angka supaya enak didengar sebelum angkanya benar. |
| Sesudah esai, di luar isi, beri "Catatan fakta": tiap klaim berangka, sumbernya, statusnya. | Menaruh sitasi, link, atau "menurut data" di dalam esai. Gaya ini tidak mengutip di isi. |
| Mengkritik lembaga dan kebijakan dengan fakta. | Menuduh orang yang masih hidup tanpa sumber, walaupun nadanya bercanda. |

## Dua belas ciri wajib

Kalau satu hilang, tulisannya tidak lagi terdengar seperti sumber.

1. **Kalimat pertama sudah isi.** Tesis universal atau peristiwa bertanggal. Tanpa salam, tanpa perkenalan, tanpa "kali ini kita bahas".
2. **Satu pertanyaan "kok bisa?".** Diajukan di babak 2, dijawab terang di babak 8.
3. **Sembilan babak berurutan**: pembuka, pintu masuk, posisi dan tujuan, titik pijak, mekanisme, titik balik, kasus berangka, jawaban dan skala, pelebaran dan penutup.
4. **Dua lapis register bergantian.** Fakta ditulis baku ("mengeluarkan paket kebijakan ekonomi"), tafsir ditulis cakap ("buat ngajuin KPR, karena cicilannya jadi murah, ya kan").
5. **"Artinya" sesudah fakta.** Tiap istilah atau aturan diterjemahkan ke akibat yang terasa. Minimal tiga kali.
6. **Tanya lalu jawab.** "Kenapa X bisa begitu yakin? Karena ...", "Sebesar apa? Coba kalian bayangin ...". Lima sampai delapan pertanyaan per 1.000 kata.
7. **Penanda topik "itu", "ini", "pun"** sesudah kata benda: "Penyebabnya itu enggak instan", "resesi ini", "Harga properti pun jadi turun".
8. **Rantai kata.** Kata benda di ujung kalimat diulang di awal kalimat berikutnya. Istilah tidak diganti sinonim.
9. **Jembatan Indonesia.** Minimal satu pembanding lokal yang konkret (bank, pemilu, harga, tempat), dan dampaknya ditarik ke "kita".
10. **Angka konkret berpasangan**, dengan tahun, satuan, dan pembanding. Reaksi sesudah angka: "Ini kan tipis banget ya. Tipis banget."
11. **Satu stakato di puncak.** Tiga sampai lima kalimat, dua sampai empat kata: "Kredit mandek. Rumah disita. Rumah dilempar ke pasar. Enggak ada yang beli."
12. **Penutup tanpa hikmah.** Satu pertanyaan terbuka dan "Kita bahas di ... selanjutnya." (pola A, bawaan), atau satu kalimat datar yang menerima kenyataan (pola B). Lalu pamit dua kalimat.

Pelengkap yang menjaga rasa: pembuka kalimat "Nah", "Jadi", "Tapi", "Jelas", "Imbasnya", "Makanya", "Bahkan". Ekor "ya kan", "gitu", "gitu loh", "tuh". Pasif "di- ... sama". Verba fisik untuk hal abstrak ("dihantam", "dilempar", "mandek", "banjir", "goyang", "merambat", "hangus"). Kredensial direndahkan ("kebetulan", "sedikit paham"). Humor kering satu sampai tiga kali, di sepertiga awal. Sapaan 6-8 per 1.000 kata.

## Takaran

Dari korpus, per 1.000 kata. Di luar rentang ini tulisan terasa lain.

| Ciri | Rentang |
|---|---|
| Panjang kalimat | median 8-12 kata, 15-25% kalimat berisi 1-4 kata, di atas 25 kata paling banyak 3% |
| "itu" | 27-30 |
| "ini" | 8-20 |
| "Jadi" di awal kalimat | 7 |
| "Nah" di awal kalimat | 4-5 |
| "Tapi" di awal kalimat | 5 |
| "Artinya" | 3,5-5 |
| Pertanyaan | 5-8 |
| Ekor partikel | 9-28 |
| Sapaan | 6-8 |
| gue atau gua | 6 tanpa anekdot, sampai 20 dengan anekdot |
| Angka | 9-30 |

## Mode

| Mode | Masukan | Hasil |
|---|---|---|
| `tulis` | Topik, dan kalau ada: bahan, angka, anekdot | Judul, esai, lalu "Catatan fakta". Tanpa penjelasan proses. Untuk `medium=presentasi`: naskah per slide (judul, isi slide, ucapan) dan slide "Sumber". |
| `alih` | Draf yang sudah ada | Esai dengan isi dan angka yang sama, susunan dan kalimatnya ditulis ulang ke gaya ini. Yang kurang untuk mengisi babak ditandai `[isi: ...]`. |
| `audit` | Draf yang mengaku bergaya ini | Daftar temuan: kutip baris, sebut ciri yang hilang atau takaran yang meleset, beri perbaikan. Jalankan pengecek, tafsirkan. Berhenti di laporan. |

## Alur

1. Baca `references/korpus.md`. Pegang bunyinya, bukan hanya aturannya.
2. Tetapkan parameter. Rumuskan pertanyaan "kok bisa?" dalam satu kalimat.
3. Kumpulkan bahan: lima sampai delapan fakta berangka, satu pintu masuk, satu pembanding Indonesia, satu titik balik, paling banyak lima istilah. Yang belum ada dicari di bahan user atau sumber, bukan dikarang.
4. Susun sembilan babak sebagai kerangka satu baris per babak. Kerangka tidak ikut diserahkan.
5. Tulis satu tarikan. Tiap paragraf mekanisme: fakta baku, "Artinya" cakap, akibat.
6. Baca nyaring dalam kepala di 140 kata per menit. Kalimat yang tidak selesai dalam satu napas dipecah.
7. Untuk presentasi: turunkan slide dari kalimat baku di naskah, sesuai `references/presentasi.md`. Lapis cakap tidak masuk slide.
8. Jalankan `scripts/cek_gaya.py` (tambah `--presentasi` untuk naskah presentasi). Perbaiki KERAS. Putuskan TINJAU dari konteks.
9. Bandingkan dengan korpus: ambil satu paragraf hasil dan satu paragraf korpus dari babak yang sama. Kalau terasa beda penulis, cari ciri mana yang hilang.
10. Serahkan: judul, esai, "Catatan fakta". Untuk presentasi: naskah per slide, dan file slide bila diminta.

## Cek akhir

1. Kalimat pertama bukan salam dan bukan pengumuman topik.
2. Pertanyaan pembuka dijawab dengan kalimat pendek yang menunjuk balik ("Nah, inilah ...", "Makanya ...").
3. Tidak ada saya, aku, kamu, Anda. Satu ejaan untuk gue atau gua. Di presentasi `audiens=kelas` atau `formal` kebalikannya: saya dan kita, tanpa gue dan lu.
4. Tidak ada "oleh karena itu", "dengan demikian", "selain itu", "namun", "sehingga", "merupakan", "kesimpulannya".
5. Tidak ada daftar berbutir, subjudul, atau tabel di dalam esai.
6. "Artinya" minimal tiga, pertanyaan yang dijawab sendiri minimal tiga, satu stakato, satu "semakin ... maka semakin ...".
7. Ada pembanding Indonesia yang konkret.
8. Sapaan sesuai parameter, tidak di awal kalimat, tidak sesudah angka.
9. Tiap angka punya baris di "Catatan fakta", atau bertanda `[cek: ...]`.
10. Tidak ada nama, kanal, atau anekdot Ferry Irwandi.
11. Penutup: pertanyaan terbuka atau kalimat menerima kenyataan, lalu pamit. Tanpa hikmah.

## Batas

Korpusnya dua video, 1.837 kata, dari subtitle otomatis. Ciri yang muncul di keduanya (hampir semua aturan di atas) kuat. Ciri yang hanya muncul sekali ditandai di rujukan dan dipakai hemat. Menambah transkrip ke `references/sumber/` lalu memperbarui `korpus.md` dan takaran akan mempertajam tiruannya.

## Rujukan

| File | Isi | Baca saat |
|---|---|---|
| `references/korpus.md` | Rekonstruksi dua naskah per babak, tabel salah dengar ASR, fakta sumber yang tidak ditiru | Selalu, sebelum menulis |
| `references/anatomi.md` | Sembilan babak, rumus kalimat per babak, rantai kata, judul, bentuk per medium | Menyusun kerangka |
| `references/suara.md` | Kata ganti, sapaan, bentuk kalimat, pembuka dan ekor, kosakata, humor, angka, hal yang tidak ada | Menulis dan menyunting kalimat |
| `references/contoh.md` | Esai contoh topik baru dengan anotasi, pasangan sebelum dan sesudah, tiruan yang gagal | Ragu bentuk hasil akhir |
| `references/presentasi.md` | Pembagian slide dan ucapan, sembilan babak jadi slide, durasi, ragam audiens, kerja sama dengan `tugas-kuliah`, format naskah | `medium=presentasi` |
| `references/contoh-presentasi.md` | Naskah presentasi 5 menit, 14 slide, `audiens=kelas` | Ragu bentuk naskah presentasi |
| `references/sumber/` | Dua subtitle mentah | Memeriksa ulang rekonstruksi |
| `scripts/cek_gaya.py` | Pengecek takaran dan larangan (Python 3, stdlib) | Sebelum menyerahkan |

Pemakaian skrip: `python3 .claude/skills/essay-style/scripts/cek_gaya.py --sapaan coy draf.md`. Untuk presentasi: `cek_gaya.py --presentasi --aku saya --sapaan teman-teman naskah.md`. Lolos pengecek tidak membuktikan gayanya kena. Pengecek hanya menghitung, telinga yang memutuskan.
