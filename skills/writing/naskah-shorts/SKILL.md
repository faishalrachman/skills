---
name: naskah-shorts
description: Menulis naskah video pendek (Shorts, Reels, TikTok) 40 detik sampai 2,5 menit yang menjelaskan cara kerja atau cara bikin sesuatu dengan penonton sebagai pelakunya. Kamu coba cara asal, ada yang rusak, kamu perbaiki, sampai "Selamat, kamu udah bikin truk". Tiga pola, yaitu rantai masalah, pemanasan (DIY singkat), dan proyek gila. Semua fakta wajib punya referensi yang benar-benar dibuka. Pakai saat user memanggil /naskah-shorts, atau meminta naskah, skrip, atau voice over untuk shorts, reels, TikTok, atau video pendek edukasi, "cara kerja X dalam semenit", "bikin X dari nol", juga saat mengubah artikel atau draf jadi naskah pendek, atau mengaudit naskah shorts. Bukan untuk esai atau video panjang (pakai essay-style).
argument-hint: "<topik atau path draf> [pola=rantai|pemanasan|proyek] [durasi=90] [format=naskah|cue|storyboard] [mode=tulis|alih|audit]"
---

# Naskah shorts

Argumen pemanggilan: `$ARGUMENTS`

Menulis narasi video pendek dengan gaya tiga naskah sumber: truk semangka, kecambah, pantai di halaman belakang. Penontonnya jadi pelaku. Dia coba cara asal, ada yang rusak, dia perbaiki, dan di akhir bendanya jadi.

Urutan kerjanya: fakta dulu, baru gaya. Yang boleh absurd cuma skala dan akibatnya. Cara kerjanya harus asli dan ada sumbernya.

## Parameter

Yang tidak disebut memakai nilai bawaan, tanpa bertanya.

| Parameter | Bawaan | Nilai | Catatan |
|---|---|---|---|
| `pola` | otomatis | `rantai`, `pemanasan`, `proyek` | Lihat Pilih pola. |
| `durasi` | ikut pola | detik | Kata = durasi × 2,27. Jadi 60 detik sekitar 136 kata. |
| `format` | `naskah` | `naskah`, `cue`, `storyboard` | `cue`: bertanda `[mm:ss]`. `storyboard`: tabel Narasi dan Gambar. |
| `mode` | `tulis` | `tulis`, `alih`, `audit` | Path draf tanpa `mode=` dibaca `alih`. |

## Fakta: tanpa referensi, tanpa klaim

Video seperti ini dipercaya penontonnya, termasuk anak-anak. Satu fakta karangan merusak semuanya, jadi bagian ini mengalahkan semua aturan gaya di bawah.

Tiap kalimat cuma punya dua status.

- **Klaim**: kalau kalimatnya salah, penonton jadi percaya hal yang keliru. Cara kerja, guna bagian, bahan, takaran, waktu, angka, rekor, nama, tanggal, cara aman. Tetap klaim walaupun dibungkus perumpamaan.
- **Cerita**: kemauan dan kelakuan kamu, akibat konyol, pertanyaan, "Selamat", ajakan.

| Kalimat | Status | Kenapa |
|---|---|---|
| "Jadi kamu pasang per daun, lembaran besi bertumpuk yang meredam guncangan." | klaim | guna bagian |
| "Ternyata dia bawa bekal sendiri di dalam bijinya." | klaim | perumpamaan, tapi isinya cara kerja biji |
| "Sekali angkut bisa bawa 450 ton." | klaim | rekor |
| "Kamu angkut pakai mobil yang kamu bikin, tapi cuma muat 10 buah." | cerita | angka milik situasi rekaan |
| "Ombaknya nyampe ruang tamu, sofanya ikut berenang." | cerita | akibat konyol yang jelas bercanda |

Aturannya:

1. **Riset dulu, baru rantai.** Cerita disusun dari fakta yang sudah punya sumber. Menulis dari ingatan lalu mencari sumber yang cocok itu terbalik, dan di situ fakta palsu masuk.
2. **Halamannya dibuka di sesi ini.** Cuplikan hasil pencarian belum cukup. Salin kalimat aslinya yang menyatakan klaim itu. URL atau kutipan dari ingatan sama dengan fakta palsu.
3. **Klaim tidak lebih kuat dari kutipannya.** Sumber bilang "can", naskah bilang "bisa", bukan "selalu". Angka tidak dibulatkan supaya lebih heboh. Kalimat yang bisa dibaca dua cara, misalnya urutan langkahnya, dicocokkan dulu ke halaman lain.
4. **Pilih sumber dari atas.** Pabriknya, lembaga standar, pemerintah, universitas, jurnal. Lalu ensiklopedia dan media besar. Forum, blog konten, dan jawaban AI tidak dipakai.
5. **Angka dan batas butuh dua halaman.** Kutipan yang cocok masih bisa salah, karena halamannya sendiri bisa salah. Waktu skill ini diuji, satu naskah kapal selam menulis "Lewat 91 meter, cahaya matahari udah enggak kelihatan", lengkap dengan URL dan kutipannya. Halaman lain bilang cahayanya baru mulai pudar di sekitar 200 meter. Kalau dua halaman saling membantah, angkanya dibuang. Rekor ditambah tanggal datanya, karena cepat basi. Takaran resep boleh dari satu halaman, asal semuanya dari resep itu.
6. **Hitungan ditulis.** Angka konversi boleh, asal bahan hitungnya bersumber.
7. **Tidak ketemu, dibuang.** Ganti dengan bagian lain yang ada sumbernya, sekalipun kamu yakin klaimnya benar. Jangan diperhalus jadi "konon" atau "katanya".
8. **Situsnya tidak bisa dibuka.** Pakai bahan dari user, ditulis `bahan user: [nama berkas]`. Kalau tidak ada, sebutkan situs yang perlu diizinkan, lalu serahkan kerangka dan daftar fakta yang harus dicari. Jangan menyerahkan naskah jadi.

Ini yang terjadi waktu contoh di folder `references/` ditulis dari ingatan dulu, baru dicek. Semuanya tadinya terasa benar.

| Dari ingatan | Isi halamannya | Jadinya |
|---|---|---|
| Es krim plastik dikocok sepuluh menit, garamnya segenggam | lima menit, setengah cup garam buat empat cup es | angkanya diganti |
| Habis dikocok, plastiknya dibilas biar enggak asin | langkah itu tidak ada | dibuang |
| Kabel pemanas lantai salju ditanam di tanah | digelar di atas pelat beton, lalu pasir, lalu insulasi | urutannya diganti |
| Superkomputer tercepat itu El Capitan | sejak Juni 2026 dilewati LineShine | hitungannya diulang |
| Enkripsi di m-banking selesai di bawah satu detik | tidak ketemu | diganti situs https, waktunya dibuang |

## Inti gaya

1. **Penonton yang mengerjakan.** Pelakunya "kamu". Narator tidak pernah menyebut dirinya.
2. **Rusak dulu, baru bagiannya.** Tiap bagian datang sebagai jawaban atas kerusakan yang baru saja terlihat. Penonton sudah butuh per daun sebelum mendengar namanya.
3. **Satu kalimat, satu gambar.** Kalau animator harus bertanya "ini gambarnya apa?", kalimatnya diganti.
4. **Ada poros yang jalan terus.** Perjalanan (jalan berlubang, tanjakan, turunan, tikungan), umur (jam, hari, minggu), atau hari (siang, sore, malam). Poros dijatuhkan di awal, lalu memasok masalah berikutnya.
5. **Satu benda taruhan.** Semangka kena semua akibatnya dan jadi satuan ukurnya: muat 10 buah, meloncat dan pecah, ribuan sampai di pasar, 450 ton sama dengan 100.000 semangka.
6. **Ujungnya balik ke awal.** Benda di kalimat pertama muncul lagi di penutup, lebih besar.

## Pilih pola

| | `rantai` | `pemanasan` | `proyek` |
|---|---|---|---|
| Buat topik | Benda atau sistem yang sudah ada: kenapa bagiannya begitu | Hal yang bisa ditiru di rumah hari ini | Mimpi kegedean di tempat yang enggak wajar |
| Misalnya | truk, kapal selam, bank, enkripsi | kecambah, es krim, tempe | pantai di halaman, salju di garasi |
| Kalimat 1 | Kemauan dan taruhan: "Panen semangkamu segunung dan harus dijual ke pasar kota di balik bukit." | "Kalau kamu [aksi sepele], selamat kamu berhasil [hasil kecil]." | "Kalau kamu [cara asal], kamu udah punya [mimpi]." |
| Kalimat 2 | Cara asal yang kurang: "..., tapi cuma muat 10 buah." | "Tapi itu baru pemanasan." | Gagal, cepat: "5 menit kemudian pasirnya jadi bubur, kursi pantaimu tenggelam." |
| Mesinnya | Masalah, lalu "Jadi kamu ..." | Perintah dan waktu tunggu | Satu beres, kurang lagi yang lain |
| Kata kerja | kamu pasang, kamu ganti | rendam, pilih, jaga | campur: "tanahnya kamu gali", "besinya dirakit" |
| Nama benda | Ditahan sampai "Selamat" | Disebut di awal | Disebut di awal |
| Tutup | Selamat, hasil, fakta ekstrem, ajakan | Hasil, Selamat dan gelar | Puncak, Selamat, ajakan |
| Ukuran | 80-115 detik, 180-260 kata | 35-60 detik, 80-135 kata | 110-165 detik, 250-375 kata |

Kalimat contoh ditiru bentuknya, bukan situasinya. "[Barang]mu segunung dan harus dijual ke seberang" cuma naskah truk yang ganti barang, dan "itu kira-kira sekian semangka" lelucon bekas. Kemauan, benda taruhan, poros, dan leluconnya dicari dari topiknya sendiri: siapa yang paling butuh benda ini, dan dia lagi mau ngapain?

Permintaan "bikin X di [tempat aneh]" berarti `proyek`. "Kenapa X begitu" atau nama benda saja berarti `rantai`. "Cara bikin X di rumah" berarti `pemanasan`.

## Kerangka

### rantai

1. **Kemauan.** Satu keadaan sehari-hari yang memaksa benda itu ada. Porosnya ikut disebut (pasar di balik bukit).
2. **Cara asal.** Yang paling gampang dicoba dulu, dan kurang.
3. **Rantai.** Satu pasang tiap 7-10 detik:

   `[Tapi | Terus | Lalu | Pas | Di ...] [yang rusak, 4-9 kata]. Jadi kamu [kerja] [bagian], [wujud atau gunanya, paling banyak 8 kata].`

4. **"Selamat, kamu udah bikin [benda]."** Namanya baru disebut di sini.
5. **Hasil** yang menjawab kalimat pertama: "Sekali jalan, ribuan semangka sampai di pasar."
6. **Fakta ekstrem**, lalu diubah ke benda taruhan: "450 ton. Itu kira-kira 100.000 semangka."
7. **Ajakan**: "Mau kita bongkar apa lagi? Tinggal komen aja."

Cara mencari rantainya: hapus satu bagian dari benda aslinya, lalu lihat apa yang rusak. Bagian yang hilangnya tidak kelihatan akibatnya tidak masuk naskah. Hasilnya untuk truk:

| Bagian | Kalau enggak ada, yang kelihatan | Masalahnya datang dari |
|---|---|---|
| rangka besi | mobil melengkung, depan terangkat | perbaikan tadi: bak penuh |
| per daun | semangka meloncat dan pecah | poros: jalan berlubang |
| roda ganda | ban belakang gepeng | perbaikan tadi: muatan berat |
| mesin diesel, gigi rendah | mogok, lalu merayap | poros: tanjakan |
| rem mesin | rem berasap | poros: turunan panjang |
| gandengan, piring putar | enggak bisa belok | perbaikan tadi: kepanjangan |
| spion | motor hampir kesenggol | orang lain di jalan |
| terpal | semangka jatuh | poros: ngebut |

Urutkan supaya perbaikan satu melahirkan masalah berikutnya. "Tapi" dipakai kalau masalahnya akibat perbaikan tadi, "Terus", "Lalu", "Pas", "Di ..." kalau tempatnya pindah. "Jadi" cuma untuk perbaikan, itu refreinnya. Bentuk penjelasannya bergilir, tidak sama dua kali berturut: tanpa penjelasan, "kayak ...", aposisi, "biar ...", "yang ...", kalimat sendiri.

### pemanasan

1. "Kalau kamu [aksi sepele], selamat kamu berhasil [hasil kecil]."
2. "Tapi itu baru pemanasan."
3. Tiga atau empat perintah pendek. Masing-masing membawa ciri yang kelihatan atau batasnya: "Jaga kapasnya tetap lembab, jangan sampai banjir." "Siram secukupnya, lalu sabar."
4. Waktu, lalu hasil pertama: "Satu dua hari, akar kecilnya nongol."
5. "Kok bisa padahal [yang disangka perlu]?" Langsung dijawab satu gambar: "Ternyata dia bawa bekal sendiri di dalam bijinya."
6. Naik tingkat: dua atau tiga perintah lagi.
7. Hasil kedua, lebih besar dari yang pertama.
8. "Selamat, sekarang kamu resmi jadi [gelar yang kebesaran]." Selesai di situ, tanpa ajakan.

### proyek

1. "Kalau kamu [cara asal], kamu udah punya [mimpi]."
2. Gagal dalam hitungan menit, kelihatan.
3. Mundur satu langkah: "Pasirnya disingkirin dulu."
4. Dasarnya dibangun benar. Kerja tukang dirapatkan jadi satu kalimat: "Dasarnya dipadetin, besinya dirakit, betonnya disemprot."
5. Dua sampai empat babak kekurangan. Bentuk lengkapnya: kurang apa ("Masa pantai enggak ada ombaknya?"), cara asal yang gagal ("Dapat tiga ombak, pinggangmu encok."), alat yang benar, bunyinya ("Wush, ombak."), kebablasan ("Kegedean."), dikecilin.
6. Satu "Rahasianya, ...": cara tukang sungguhan yang tidak disangka orang.
7. Satu benda ditanam, dijawab di seperlima akhir: "Diam-diam kamu selipin juga kabel tipis. Buat apa? Nanti malam kamu tahu." Lalu "Ingat kabel tipis tadi? Itu serat optik."
8. Hari bergerak: siang ada yang enggak nyaman, sore dinikmati, malam puncaknya.
9. Puncak: tiga aksi pendek dan satu bunyi. "Ambil papan selancar, tunggu ombaknya, berdiri, dan piur!"
10. "Selamat, kamu udah bikin [mimpi] di [tempat]. Habis ini mau buat apa lagi? Komen."

## Kalimat

| Aturan | Begini | Bukan begini |
|---|---|---|
| Sesudah "kamu", kata kerja telanjang | "Jadi kamu pasang spion besar." | "Jadi kamu memasang spion besar." |
| Benda yang dikerjakan boleh maju ke depan | "Tanahnya kamu gali miring." | "Kamu menggali tanah dengan kemiringan tertentu." |
| Benda yang sudah ada di layar pakai "-nya" | "Pompanya keselek." | "Pompa tersebut tersumbat." |
| Masalah itu kejadian, bukan sifat | "Mobilnya melengkung, depannya terangkat." | "Mobilnya jadi kurang stabil." |
| Istilah langsung disusul wujud atau gunanya | "Per daun, lembaran besi bertumpuk yang meredam guncangan." | "Suspensi leaf spring sebagai sistem peredam." |
| Istilah asing diganti wujudnya | "piring putar", "selokan berkisi", "mesin peniup" | "fifth wheel", "overflow", "blower" |
| Cara kerja: ikuti bendanya bergerak | "Udaranya ditiup masuk, airnya terdorong keluar." | "Perbedaan tekanan menghasilkan gelombang." |
| Perumpamaan dari isi rumah | "kayak tangga", "kayak bak mandi", "panas kayak wajan" | "bagaikan samudra luas" |
| "Selamat" datar | "Selamat, kamu udah bikin truk." | "Selamat! Kamu berhasil menciptakan truk yang luar biasa!" |

Kata di kiri tidak muncul sekali pun di ketiga sumber:

| Jangan | Pakai |
|---|---|
| tidak, sudah, hanya, sangat, seperti | enggak, udah, cuma, banget, kayak |
| untuk, agar, supaya | buat, biar |
| dengan, menggunakan | sama, pakai |
| karena | biar, atau pecah jadi dua kalimat |
| jika, ketika, saat, setelah | kalau, pas, begitu, terus |
| namun, sehingga | tapi, jadi |
| adalah, merupakan, sebuah, secara, tersebut | buang |
| nah, bayangin, jadi gini, guys | buang |

Imbuhan yang bikin bunyinya lisan: "-in" (disingkirin, kecilin), "ke-" tak sengaja (kegedean, kepanjangan, kesenggol, keselek), "ny-" dan "ng-" (nyampe, nyelip, ngikutin).

### Takaran

| Ukuran | truk | kecambah | pantai | Sasaran |
|---|---|---|---|---|
| Panjang | 234 kata, 1:40 | 97 kata, 0:45 | 323 kata, 2:23 | ikut pola |
| Kata per menit | 140 | 128 | 136 | 136 |
| Median kata per kalimat | 8 | 6,5 | 6 | 6-8 |
| Kalimat terpanjang | 14 | 13 | 17 | pembuka 17, lainnya 15 |
| "kamu" per 100 kata | 5,6 | 4,1 | 4,0 | 4-6 |
| "-nya" per 100 kata | 6,4 | 7,2 | 12,1 | 6-12 |
| Pertanyaan di badan | 0 | 1 | 3 | ikut pola |
| Angka | 3 | 0 | 3 | 0-4, satuannya ditulis utuh |
| Tanda seru | 0 | 0 | 1 | 0-1, cuma sesudah bunyi |

### Humor

Lucunya dari akibat yang ditulis datar, dua sampai empat kata, di ujung kalimat.

- Benda mati kena nasib orang: "pompanya keselek", "sofanya ikut berenang".
- Badan kamu jadi korban: "pinggangmu encok".
- Usaha besar, hasil kecil: "Dapat tiga ombak."
- Gelar kebesaran: "resmi jadi petani".

`rantai` hampir tanpa lelucon, lucunya dari bendanya yang makin aneh. `pemanasan` satu atau dua. `proyek` kira-kira satu tiap 25 detik. Tanpa meme, tawa tertulis, atau plesetan tokoh.

### Topik yang tidak bisa dipegang

Uang, enkripsi, pajak, algoritma: cari dulu benda gantinya, lalu taruh di tempat yang dikenal penonton (kelas, warung, kantin). Satu konsep satu benda, dari awal sampai akhir. Data jadi surat, kunci publik jadi gembok, sertifikat jadi cap guru piket. Benda gantinya tidak boleh membalik cara kerja aslinya, dan yang disederhanakan ditulis di baris "Penyederhanaan" sesudah tabel Referensi.

### Yang bisa ditiru dan bisa mencelakai

Listrik, api, bahan kimia, ketinggian, makanan: cara amannya jadi bagian cerita, bukan peringatan di akhir. "Yang masuk air cuma cahaya, bukan listrik. Aman." Cara aman itu klaim, jadi ikut butuh referensi.

### Tidak pernah ada

Salam, "tahukah kamu", "pernah nggak sih", "kali ini kita", pertanyaan sebagai kalimat pertama, "pertama, kedua, ketiga", rangkuman, hikmah, "jangan lupa like dan subscribe", tagar, emoji, label HOOK atau CTA di dalam narasi.

### Gejala meleset

Naskah shorts yang bagus menurut kebiasaan umum tetap bisa meleset dari gaya ini. Ini yang keluar waktu tiga topik ditulis tanpa skill ini:

| Keluarnya begini | Yang salah | Betulkan |
|---|---|---|
| "Kenapa [benda] harus [hal aneh] tiap tiga bulan?" | Penonton disuruh penasaran, bukan disuruh kerja | Kasih kamu kemauan dan cara asal yang gagal |
| "[Benda] ini bisa jalan 30 tahun tanpa isi ulang. Tekanannya ..." | Tumpukan fakta menarik, tidak ada yang rusak | Satu fakta cuma masuk kalau dia menjawab kerusakan |
| "Kita bikin [benda] di lapangan, mumpung satpamnya ngopi." | Narator ikut main | Pelakunya kamu, dan kalimat pertamanya cara asal |
| "Nah, di sini orang paling sering gagal." | Suara guru tutorial | Langsung batasnya: "jangan sampai banjir" |
| "Kamu" cuma muncul di kalimat terakhir | Kamu jadi penonton | 4-6 "kamu" per 100 kata, sejak kalimat pertama |
| "Memang dipakai di [benda] sungguhan", tanpa tautan | Klaim dijamin penulisnya sendiri | Buka halamannya, atau buang |

## Alur

1. Tetapkan pola, durasi, benda taruhan, dan poros.
2. Riset. Kumpulkan calon bagian atau langkah, cari halamannya, lalu ambil kalimat aslinya dengan `cek_naskah.py --cari 'pola' URL [URL ...]`. Situs yang ditolak jaringan langsung ketahuan, jadi pindah ke halaman yang bisa dibuka (biasanya Wikipedia). Untuk angka, minta dua halaman sekaligus. Isi tabel bahan: bagian, yang rusak tanpanya, cara kerja, URL, kutipan asli. Baris tanpa kutipan dicoret.
3. Susun kerangka hanya dari baris yang tersisa. Buka contoh yang sepola di `references/`.
4. Tulis narasinya satu tarikan, lalu baca nyaring dalam kepala.
5. Jalankan `cek_naskah.py --narasi`. Perbaiki KERAS, putuskan TINJAU dari konteks.
6. Jalankan `cek_naskah.py --nomor`, lalu isi tabel Referensi dan baris Cerita memakai nomor itu. Satu pasang masalah dan perbaikan boleh satu baris.
7. Jalankan `cek_naskah.py`, lalu `cek_naskah.py --buka` untuk mencocokkan kutipan dengan halamannya. Kalau skripnya tidak bisa membuka situs, buka ulang dengan alat web dan tanyakan apakah kutipan itu ada persis di halaman.
8. Baca klaim dan kutipannya berdampingan. Kutipan yang cuma membahas topik yang sama, tapi tidak menyatakan klaimnya, tidak lolos.
9. Serahkan. Tanpa cerita proses.

`alih`: isi draf jadi bahan, tapi klaimnya tetap dicarikan referensi. Yang tidak ketemu dibuang dan disebutkan di bawah naskah. `audit`: laporkan saja. Klaim tanpa sumber lebih dulu, lalu pelanggaran gaya dengan kutipan barisnya dan perbaikannya.

## Keluaran

```
[narasi, satu ketukan per baris, baris kosong antar babak]

---
Pola: rantai. 234 kata, sekitar 103 detik.

## Referensi

| Kalimat | Klaim | Sumber | Kutipan asli |
|---|---|---|---|
| 5-6 | [isi klaimnya] | [nama halaman](URL) | "kalimat persis dari halaman itu" |

Cerita: 1-4, 24-25, 29-30
Hitungan: kalimat 28 = [angka bersumber] ÷ [angka bersumber]
Penyederhanaan: [kalau ada]
```

Tiap nomor kalimat harus ada di tabel atau di baris Cerita, tanpa kecuali. Angka diberi dua tautan di baris yang sama. Untuk `cue`, tambahkan hasil `cek_naskah.py --cue`. Untuk `storyboard`, narasinya jadi tabel Narasi dan Gambar. Judul hanya bila diminta, dan untuk `rantai` judulnya tidak membocorkan nama benda.

## Contoh

Tiga naskah sumber, ditiru bunyinya, bukan situasinya. Kalau aturan di atas bertentangan dengan bunyinya, bunyinya yang benar. Faktanya jangan disalin begitu saja: referensinya ada di `references/fakta-sumber.md`, dan tiga klaim di sana belum terbukti.

### rantai: truk

```
Panen semangkamu segunung dan harus dijual ke pasar kota di balik bukit.
Kamu angkut pakai mobil yang kamu bikin, tapi cuma muat 10 buah.

Berarti tempatnya harus jauh lebih besar. Jadi kamu sambung bak besar di belakangnya.
Tapi pas diisi penuh, mobilnya melengkung, depannya terangkat.
Jadi di bawahnya kamu pasang rangka besi panjang kayak tangga.
Terus di jalan berlubang, semangkanya meloncat dan pecah.
Jadi kamu pasang per daun, lembaran besi bertumpuk yang meredam guncangan.
Tapi ban belakangnya gepeng.
Jadi kamu pasang roda ganda biar bebannya dibagi ke banyak ban.
Di tanjakan bukit, mesin kecilmu mogok.
Jadi kamu ganti mesin diesel besar yang kuat menarik beban berat.
Tapi jalannya masih merayap.
Jadi kamu tambah banyak gigi. Gigi rendah bikin rodanya pelan tapi tenaganya besar.
Lalu di turunan panjang, remnya panas sampai berasap.
Jadi kamu bikin rem mesin, mesinnya ikut menahan laju.
Tapi trukmu kepanjangan, enggak bisa belok di tikungan tajam.
Jadi kamu potong jadi kepala dan gandengan, disambung piring putar.
Pas belok, motor di samping enggak kelihatan, hampir kesenggol.
Jadi kamu pasang spion besar.
Terus pas ngebut, semangka paling atas bisa jatuh.
Jadi baknya kamu tutup terpal, diikat kencang.

Selamat, kamu udah bikin truk.
Sekali jalan, ribuan semangka sampai di pasar.

Dan truk terbesar di dunia ada di tambang. Bannya lebih tinggi dari dua orang dewasa dan sekali angkut bisa bawa 450 ton.
Itu kira-kira 100.000 semangka.

Mau kita bongkar apa lagi? Tinggal komen aja.
```

Sepuluh pasang masalah dan perbaikan. Masalahnya 4-9 kata, perbaikannya 5-11. Satu selip yang tidak ditiru: "trukmu" membocorkan nama benda sebelum "Selamat".

### pemanasan: kecambah

```
Kalau kamu taruh kacang hijau di kapas basah, selamat kamu berhasil membuat kecambah.
Tapi itu baru pemanasan.

Biar makin sempurna, rendam dulu bijinya beberapa jam.
Pilih yang utuh dan tenggelam.
Jaga kapasnya tetap lembab, jangan sampai banjir.

Satu dua hari, akar kecilnya nongol.
Kok bisa padahal belum dikasih pupuk?
Ternyata dia bawa bekal sendiri di dalam bijinya.

Begitu daunnya muncul, pindahkan ke tanah.
Taruh di tempat yang kena cahaya matahari.
Siram secukupnya, lalu sabar.

Beberapa minggu lagi, dia bisa berbunga bahkan punya polong.
Dari satu biji, kamu bisa panen banyak biji.
Selamat, sekarang kamu resmi jadi petani.
```

Dua kali "Selamat": yang kecil di awal, yang kebesaran di akhir. "Lalu sabar" diperlakukan sebagai satu langkah kerja.

### proyek: pantai di halaman belakang

```
Kalau kamu tuang pasir satu truk di halaman belakang, terus disiram air, kamu udah punya pantai pribadi.
5 menit kemudian pasirnya jadi bubur, kursi pantaimu tenggelam.

Pasirnya disingkirin dulu.
Tanahnya kamu gali miring. Dangkal di dekat rumah, makin jauh makin dalam.
Tiap 10 meter turunnya cuma 1 meter biar landai kayak pantai beneran.
Dasarnya dipadetin, besinya dirakit, betonnya disemprot ngikutin lengkungannya, terus dilapis anti bocor.
Pasirnya kamu tebar lagi, airnya masuk.
Airnya nyelip ke sela pasir tapi mentok di lapisan anti bocor.
Kanan kirinya juga dilapis sampai di atas garis air. Jadi enggak meresap ke tanah.

Baru diinjak sekali, pasirnya longsor ke tengah, pompanya keselek.
Rahasianya, pasir di dalam air harus dilem.
Butiran kuarsa diaduk sama resin, diratain terus dibiarin keras.
Diam-diam kamu selipin juga kabel tipis di sela-selanya. Buat apa? Nanti malam kamu tahu.

Sekarang airnya bening, sayangnya diam kayak bak mandi.
Masa pantai enggak ada ombaknya?
Kamu dorong pakai papan. Dapat tiga ombak, pinggangmu encok.
Di ujung yang paling dalam, kamu bangun ruang beton kosong. Di atasnya dipasang mesin peniup.
Udaranya ditiup masuk, airnya terdorong keluar. Wush, ombak.
Kegedean. Ombaknya nyampe ruang tamu, sofanya ikut berenang.
Tiupannya kamu kecilin.
Di ujung pantai dipasang selokan berkisi.
Air yang kelewatan jatuh ke situ, disaring, balik lagi ke kolam.

Ruang mesinnya jelek banget. Kamu bungkus pakai batu karang buatan.
Di sebelahnya sekalian dibikin gua, lengkap sama bangku rahasia.
Siangnya, pasir daratnya panas kayak wajan.
Kamu tanam pohon kelapa, bikin gubuk jerami, dan kelapanya dipetik dulu sebelum jatuh ke kepala.
Di pojoknya kamu taruh alat pemanggang. Sorenya bakar daging. Wanginya nyampe ke mana-mana.

Terus mataharinya tenggelam.
Ingat kabel tipis tadi? Itu serat optik.
Kotak lampunya di tempat kering, kabelnya lewat pipa di bawah pasir.
Yang masuk air cuma cahaya, bukan listrik. Aman.
Sekali pencet, dasar kolamnya berkilau kayak bintang jatuh ke laut.

Ambil papan selancar, tunggu ombaknya, berdiri, dan piur!
Selamat, kamu udah bikin pantai di halaman belakang.
Habis ini mau buat apa lagi? Komen.
```

"Kamu" untuk keputusan dan kelakuan, "di-" untuk kerja tukang. Kabel tipis ditanam di 0:54, dijawab di 1:58.

## Cek akhir

1. Tiap kalimat berstatus. Tiap klaim punya URL yang dibuka di sesi ini dan kutipan yang menyatakan klaim itu. Tiap angka punya halaman kedua.
2. Kalimat pertama kejadian atau aksi "kamu", bukan pertanyaan dan bukan salam.
3. Tiap masalah bisa digambar. Tiap bagian datang sesudah ada yang rusak.
4. Tidak ada "kamu me-". Tidak ada "tidak".
5. Ada satu benda taruhan dan satu poros yang jalan dari awal sampai akhir, dan keduanya bukan pinjaman dari contoh.
6. "Selamat" ada, datar, dan penutupnya kembali ke kalimat pertama.
7. Dibaca nyaring, tidak ada kalimat yang kehabisan napas.

## Rujukan

| File | Isi | Baca saat |
|---|---|---|
| `references/contoh-rantai.md` | Enkripsi: topik abstrak, lengkap dengan Referensi, Cerita, dan Hitungan | Pola `rantai` |
| `references/contoh-pemanasan.md` | Es krim: takaran dan cara aman di dalam perintah | Pola `pemanasan` |
| `references/contoh-proyek.md` | Musim salju di garasi: satu "Rahasianya", satu benda yang ditanam lalu dijawab | Pola `proyek` |
| `references/contoh-alih.md` | Lift: paragraf baku jadi naskah 40 detik | Mode `alih` |
| `references/fakta-sumber.md` | Referensi fakta di tiga naskah sumber, dan tiga klaim yang belum terbukti | Ada klaim sumber yang mau dipakai lagi |
| `scripts/cek_naskah.py` | Pencari kalimat asli di halaman web, pengecek gaya, kelengkapan referensi, dan kecocokan kutipan (Python 3, stdlib) | Langkah 2, 5 sampai 7 |

Pemakaian skrip: `python3 [folder skill ini]/scripts/cek_naskah.py --narasi draf.md`. Lolos pengecek belum berarti gayanya kena atau faktanya benar. Skrip cuma menghitung dan mencocokkan, yang menilai tetap kamu.
