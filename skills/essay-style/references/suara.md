# Suara: orang, register, kalimat, kosakata, humor, angka

Diturunkan dari `korpus.md`. Angka takaran dihitung pada teks rekonstruksi (A 855 kata, B 982 kata), per 1.000 kata.

## Inti suara

Seorang teman yang kebetulan paham bidangnya, bercerita di tongkrongan. Faktanya ditulis seperti berita, tafsirnya diucapkan seperti obrolan. Dua lapis ini bergantian di tiap paragraf, dan di situlah gayanya.

| Lapis | Dipakai untuk | Ciri | Contoh |
|---|---|---|---|
| Baku | Fakta, tanggal, angka, nama lembaga, aturan | Verba me- dan di- lengkap, kata benda abstrak, tanpa partikel | "Bank Sentral Amerika, The Fed, itu mengeluarkan paket kebijakan ekonomi dengan menurunkan suku bunga hingga satu persen." |
| Cakap | Tafsir, akibat, reaksi, motif, ajakan | Verba ng- dan -in, partikel, sapaan, gue dan lu | "Jadi stimulus buat masyarakat Amerika Serikat buat ngajuin KPR ataupun kredit usaha, karena cicilannya jadi murah, ya kan." |

Satu kalimat boleh memuat keduanya: rangka baku, ekor cakap ("Elector itu diusung partai, coy, dan sudah jadi ketentuan bagi elector untuk memilih presiden yang diusung sama partai mereka tuh.").

Kalau seluruh paragraf baku, hasilnya artikel berita. Kalau seluruhnya cakap, hasilnya status media sosial. Dua-duanya bukan gaya ini.

## Kata ganti dan sapaan

| Kata | Dipakai untuk | Contoh |
|---|---|---|
| gue atau gua | Diri penulis. Pilih satu ejaan per tulisan (bawaan: gue). | "Bagi gua sendiri film ini sangat luar biasa." |
| lu | Orang kedua dalam pengandaian, bukan menyapa pembaca langsung | "ketika lu pegang MBS saat itu, ya lu untung besar" |
| kalian | Pembaca, saat diajak melakukan sesuatu | "Coba kalian bayangin ..." |
| teman-teman | Pembaca, saat disebut sebagai sasaran tulisan. Sekali. | "konten ini gua bikin buat teman-teman yang ..." |
| kita | Orang Indonesia, atau penulis dan pembaca yang berjalan bersama | "Di Indonesia kita melaksanakan ...", "kita coba ambil contoh kasus", "Kita bahas di konten selanjutnya" |
| mereka | Lembaga, kelompok | "menurut mereka, ya ini nggak ada ruginya" |
| dia, ia | Satu tokoh. "ia" hanya di kalimat baku. | "ia semakin rugi", "dia bakal semakin untung" |
| bokap gue | Ayah. Kerabat lain mengikuti: nyokap, abang. | "Karena bokap gue ini dosen hukum tata negara" |
| si [nama] | Tokoh, nada akrab, sekali atau dua kali | "Makanya si Trump itu menang." |

Tidak dipakai: saya, aku, kamu, Anda, kau, penulis, kami.

Takaran gue/gua: 6 per 1.000 kata bila tanpa anekdot (A), 20 bila ada anekdot (B). Di luar babak 3 dan pamit, gue hampir tidak muncul. Penjelasan inti digerakkan oleh tokoh dan lembaga, bukan oleh penulis.

### Sapaan di ujung klausa

Parameter `sapaan=`. Di subtitle tertulis "Pak" dan "Boy", kata aslinya tidak bisa dipastikan. Bawaan `coy`. Nilai lain bebas (`bro`, `cuy`, `bos`, `gaes`, `kawan`, `Pak`), `sapaan=kosong` untuk tanpa sapaan.

| Aturan | Contoh korpus |
|---|---|
| Letaknya sesudah predikat yang bernada reaksi atau penekanan, sebelum koma atau titik | "begitu kuat, {sapaan}, di Amerika", "sangat-sangat mengejutkan, {sapaan}", "kacau, {sapaan}" |
| Menempel pada kalimat yang membelokkan atau mengumumkan | "Tapi di Amerika mainnya gak gitu, {sapaan}.", "Gambarannya gini, {sapaan}." |
| Tidak di awal kalimat, tidak sesudah angka, tidak di kalimat pembuka dan pamit | |
| Tidak dua kali dalam satu kalimat, jarang dua kalimat berturut-turut | |

Takaran: 6-8 per 1.000 kata, tersebar di babak 5 sampai 8.

## Bentuk kalimat

Sebaran panjang kalimat (kata per kalimat) di korpus:

| | Median | Rata-rata | 1-4 kata | 5-12 kata | 13-25 kata | di atas 25 | Terpanjang |
|---|---|---|---|---|---|---|---|
| A | 9 | 10,7 | 16% | 51% | 30% | 2% | 29 |
| B | 10 | 10,7 | 21% | 42% | 34% | 3% | 29 |

Sasaran: median 8-12, seperlima kalimat sangat pendek, hampir tidak ada yang lewat 25 kata. Kalimat panjang selalu diapit kalimat pendek.

### Penanda topik: itu, ini, pun

Ciri paling sering dan paling mudah hilang saat ditiru.

| Penanda | Fungsi | Takaran | Contoh |
|---|---|---|---|
| [kata benda] itu | Menandai subjek sebelum predikat | 27-30 | "Penyebabnya itu enggak instan.", "California itu punya 55 elector", "presiden Amerika itu ditentukan sama ..." |
| [kata benda] ini | Menunjuk hal yang baru saja disebut | 8-20 | "resesi ini", "langkah Burry ini", "Jatuhnya Lehman Brothers ini impactnya ..." |
| [kata benda] pun | Akibat yang ikut terjadi, atau "bahkan" | 3-5 | "Harga properti pun jadi turun", "Burry pun untung besar", "Bahkan The Fed pun mengamini itu" |
| itu ... itu | Subjek panjang ditutup "itu", predikat dibuka "itu" lagi | sesekali | "properti yang terlihat sangat kuat saat itu, itu justru bisa jadi sumber petaka" |
| inilah, itulah, di situlah | Menunjuk balik dengan tekanan | 1-3 per esai | "Nah, di situlah titik awal bencana ...", "Itulah yang terjadi di Amerika saat itu." |

Kalimat "The Fed menurunkan suku bunga" ditulis "The Fed itu menurunkan suku bunga". "Merupakan" dan "adalah" sebagai kopula hampir tidak dipakai: "bokap gue ini dosen", bukan "ayah saya adalah seorang dosen".

### Pembuka kalimat

| Pembuka | Fungsi | Takaran | Contoh |
|---|---|---|---|
| Jadi, Jadi ya | Merangkum langkah, menarik kesimpulan kecil | 7 | "Jadi orang-orang lihat bisnis properti saat itu sangat-sangat menjanjikan." |
| Nah | Langkah baru, tokoh baru, atau menunjuk balik | 4-5 | "Nah, Lehman Brothers, salah satu bank investasi ...", "Nah, yang menarik adalah ..." |
| Tapi | Membelokkan | 5 | "Tapi ada satu orang yang namanya ..." |
| Artinya | Menerjemahkan fakta baku ke akibat yang terasa | 3,5-5 | "Artinya dia melawan pasar properti." |
| Jelas | Akibat yang dianggap pasti | 1-6 | "Jelas semua rentetan ini menyebabkan ...", "jelas ini berpengaruh pada ..." |
| Karena | Menjawab pertanyaan yang baru diajukan | 2-6 | "Karena pasar properti waktu itu begitu kuat" |
| Dan | Menambah satu fakta, sering di akhir rangkaian | 3 | "Dan kekacauan ini merambat ke seluruh penjuru dunia" |
| Imbasnya, Hasilnya, Akhirnya | Akibat, satu kata lalu koma | 1 per esai tiap kata | "Imbasnya, masyarakat kategori subprime mortgage adalah yang pertama ..." |
| Makanya | Kesimpulan yang menjawab pertanyaan awal | 1-2 | "Makanya konten ini gua bikin ..." |
| Bahkan | Menaikkan satu tingkat | 1-2 | "Bahkan The Fed pun mengamini itu." |
| Misalnya, Kalau kita ..., Biar lebih gampang dipahami | Membuka contoh | 1 tiap bentuk | |
| Waktu itu, Pada tahun [X], Di tahun itu | Jangkar waktu | 3-6 | "Waktu itu kan developer banyak banget tuh ..." |
| Walaupun | Koreksi atau pengecualian | 1-2 | "Walaupun gue bilang gitu ya, sebenarnya ..." |
| Oke dah, balik lagi. | Menutup celetukan panjang | 0-1 | B3 |

Tidak dipakai sebagai pembuka: Oleh karena itu, Dengan demikian, Selain itu, Namun, Sehingga, Adapun, Di sisi lain, Lebih lanjut, Sementara itu, Pertama, Kedua.

### Tanya lalu jawab

Penulis mengajukan pertanyaan yang akan muncul di kepala pembaca, lalu langsung menjawabnya. Takaran 5-8 pertanyaan per 1.000 kata.

| Bentuk | Contoh |
|---|---|
| Kenapa X? Karena Y. | "Kenapa Lehman Brothers bisa begitu yakin? Karena pasar properti waktu itu begitu kuat" |
| Rantai tiga tingkat (hanya di anekdot) | "Kenapa gua bisa paham? Karena ... Kenapa gue suka nonton berita? Karena ... Kenapa gue nanya gitu? Karena ..." |
| Sebesar apa? Coba kalian bayangin ... | A9 |
| Pertanyaan pengandaian, dijawab "Itulah ..." | "Apa dampaknya pada perekonomian Indonesia? Itulah yang terjadi di Amerika saat itu." |
| Pertanyaan retoris berisi keheranan | "siapa yang bayangin coba, orang kayak Trump bisa bener-bener jadi presiden?" |
| Pertanyaan terbuka di penutup, tidak dijawab | "Lalu pertanyaannya, apakah kondisi serupa akan terjadi di Indonesia?" |

Jawaban tidak pernah ditunda lebih dari satu kalimat, kecuali pertanyaan penutup.

### Ekor kalimat

Partikel di ujung klausa, sebelum koma atau titik. Takaran 9-28 per 1.000 kata: rendah di bagian kronologi (A), tinggi di bagian anekdot dan penjelasan aturan (B).

| Ekor | Fungsi | Contoh |
|---|---|---|
| ya kan, kan | Meminta persetujuan atas hal yang dianggap wajar | "karena cicilannya jadi murah, ya kan", "Harga properti pun jadi turun, ya kan." |
| gitu, gitu loh | Menutup parafrasa atau penjelasan | "fokus pada pengembangan program pengajuan KPR, gitu", "Apapun bisa terjadi, gitu loh." |
| ya | Jeda sesudah frasa pembuka atau di tengah klausa | "Karena namanya kontestasi politik ya, itu nggak bisa ditebak.", "Walaupun gue bilang gitu ya, ..." |
| tuh, nih | Menunjuk | "developer banyak banget tuh", "gue sedikit paham nih" |
| aja | Membatasi | "ditentukan sama 538 elector itu aja" |
| ya udah | Menerima akibat | "ya udah, dianggap hangus atau nol", "Jadi ya udah, karena alasan kayak gitulah ..." |
| coba | Menguatkan pertanyaan atau ajakan | "siapa yang bayangin coba", "Coba kalian bayangin" |
| -lah | Menegaskan penilaian | "oke bangetlah" |

"ya" juga dipakai sebagai pembuka jawaban yang terasa jelas: "Ya karena electoral system.", "Ya ketika Amerika yang gede itu goyang, ...".

### Pola kalimat tetap

| Pola | Rumus | Contoh |
|---|---|---|
| Berbanding | Semakin A, maka semakin B. | "Semakin banyak populasinya, maka semakin banyak pula elector-nya." |
| Berbanding berpasangan | semakin A, ia semakin rugi. Tapi ketika B, dia bakal semakin untung. | A7 |
| Aposisi | Nama, penjelasan satu frasa, lalu predikat | "Lehman Brothers, salah satu bank investasi terbesar di Amerika saat itu, melihat ..." |
| Istilah sesudah uraian | uraian Indonesia, lalu "namanya X", "yang dikenal dengan nama X", "disebut dengan X", "yaitu X" | "punya surat berharga, namanya MBS", "apa yang dikenal sebagai pemilu langsung" |
| Istilah dan padanan | X atau Y | "bubble atau gelembung", "hangus atau nol" |
| Gema | Frasa penilaian diulang sebagai kalimat sendiri | "Ini kan tipis banget ya. Tipis banget." |
| Tiga serangkai berawalan sama | A yang ..., A yang ..., A yang ... | "daerah-daerah yang maju, daerah-daerah yang padat penduduk, daerah-daerah yang sebenarnya populasinya gede", "jauh lebih populer, jauh lebih ..., jauh lebih dicintai masyarakat" |
| Tiga butir baku | A, B, maupun C | "dari masyarakat, pasar, maupun kritikus film" |
| Stakato | 3-5 kalimat, 2-4 kata tiap kalimat | "Kredit mandek. Rumah disita. Rumah dilempar ke pasar. Enggak ada yang beli. Amerika banjir properti." |
| Kalimat satu kata | Sesudah kalimat panjang | "Dinamis.", "Mendominasi.", "Kurang-kurangin." |
| Seandainya | Kalau kita pakai [aturan yang dikenal], artinya ... | B7 |
| Batas ekstrem | walaupun ... cuma [satu], ... seluruh ... | "walaupun kemenangannya itu cuma satu suara, itu punya hak untuk mengklaim seluruh suara" |
| Bukan hanya | Enggak cuma A, tapi B. Enggak cuma di A, di B pun ... | "enggak cuma Burry, tapi ada beberapa orang lain" |
| Penilaian sudut pelaku | menurut mereka, ya ini ... | A5 |

### Pasif dan kata depan

| Bentuk di korpus | Bukan |
|---|---|
| di- ... sama: "dilempar lagi sama Lehman Brothers", "diprediksi sama Burry", "ditentukan sama 538 elector", "diusung sama partai mereka", "diawali sama rentetan peristiwa" | "oleh" (sekali di korpus, di kalimat baku) |
| buat: "stimulus buat masyarakat", "buat ngajuin KPR", "Butuh 10 tahun buat Amerika" | "untuk" tetap dipakai di kalimat baku. Perbandingan kira-kira 1:1. |
| sama (dan, dengan): "Al Gore sama George W. Bush", "puas sama film ini", "bergantung sama populasi" | "dengan" di kalimat baku: "dengan menurunkan suku bunga" |
| ketimbang, daripada | "dibandingkan dengan" |
| ke gua, ke bokap gua | "kepada" (sekali, baku: "lebih fokus kepada negara-negara bagian") |
| kayak | "seperti" |
| pas, waktu | "ketika" tetap dipakai di kalimat baku |

## Kosakata

### Verba fisik untuk kejadian abstrak

Peristiwa ekonomi dan politik diceritakan dengan kata kerja yang bisa dibayangkan badan.

| Kata | Konteks |
|---|---|
| dihantam | "Amerika Serikat dihantam resesi ekonomi" |
| dilempar | "rumah yang disita itu dilempar lagi ... di pasar" |
| mandek | "Kredit mandek." |
| banjir | "Amerika banjir properti." |
| goyang | "ketika Amerika yang gede itu goyang" |
| merambat | "kekacauan ini merambat ke seluruh penjuru dunia" |
| hangus | "dianggap hangus atau nol" |
| pegang | "ketika lu pegang MBS" |
| melawan | "dia melawan pasar properti" |
| kantong, jatah | "kantong suara", "55 jatah elector" |

Kata benda berat untuk bobot: petaka, bencana, kejanggalan, rentetan, kekacauan, ancaman. Dipasangkan dengan verba baku: "sumber petaka", "titik awal bencana", "menyadari satu kejanggalan besar".

### Penguat

| Bentuk | Contoh | Catatan |
|---|---|---|
| Ulang penuh | sangat-sangat, bener-bener, benar-benar | A: 6 kali, B: 1 kali. Ini ciri, bukan kelemahan. |
| begitu + sifat | "begitu hebat", "begitu kuat", "begitu yakin" | Di kalimat baku |
| banget | "rakus banget", "sulit banget", "tipis banget", "banyak banget" | Di kalimat cakap |
| luar biasa, drastis, besar | "film yang luar biasa", "meningkat drastis", "sukses besar", "untung besar", "menang besar" | "[kata] besar" sebagai penilaian hasil |
| ter-, paling | "yang terkuat", "kemungkinan tergila", "margin paling kecil dalam 176 tahun" | Superlatif selalu diberi cakupan |
| gila | "kemungkinan tergila", "dianggap orang gila" | Untuk hal yang melawan dugaan |

Penguat hanya menempel pada hal yang lalu dibuktikan dengan angka atau kejadian.

### Verba cakap

Bentuk ng- dan -in menggantikan me-kan pada kalimat cakap.

| Cakap | Baku yang tidak dipakai di lapis cakap |
|---|---|
| ngajuin, ngasih, ngerti, ngajak, nanya, nonton, bikin | mengajukan, memberi, mengerti, mengajak, bertanya, menonton, membuat |
| dibintangin, bayangin, ceritain, dijumlahin, ngeluarin | dibintangi, bayangkan, ceritakan, dijumlahkan, mengeluarkan |
| pengen, pingin, bakal, udah, emang, cuma, aja, kayak, gede, gimana, gitu, gini | ingin, akan, sudah, memang, hanya, saja, seperti, besar, bagaimana, begitu, begini |
| nyampe, balik, tabok, sangar, bokap | sampai, kembali, tampar, garang, ayah |

Negasi: nggak, enggak, gak. "kagak" sekali per esai sebagai warna. "tidak" hanya di dalam frasa baku ("berpendapatan rendah dan tidak tetap"). "bukan" untuk kata benda.

Pasangan baku dan cakap boleh muncul berdekatan untuk kata yang sama, mengikuti lapisnya: "dijumlahin" lalu "setelah dijumlahkan", "mengeluarkan paket kebijakan" lalu "ngeluarin program".

### Kata baku yang justru khas

Kata ragam berita yang dipakai tanpa canggung di tengah obrolan: menyelenggarakan, petahana, kontestasi politik, mengamini, perihal, dengan fasih menceritakan, menyatakan ketidaksanggupan, menganut sistem, berhak mengklaim, keluar sebagai pemenang, telah dikalkulasikan, sudah jadi ketentuan, tersebut, pula.

### Istilah Inggris

| Aturan | Contoh |
|---|---|
| Hanya kata benda dan istilah, bukan kata sambung | experience, development, impact, collapse, chaos, margin, bubble |
| Imbuhan Indonesia menempel langsung | "impactnya", "elector-nya" |
| Satu frasa Inggris utuh per esai, sebagai celetukan | "and many more" |
| Istilah asing yang punya padanan sehari-hari diganti padanan itu | mortgage jadi KPR, incumbent jadi petahana, direct election jadi pemilu langsung, voting booth jadi bilik suara |
| Singkatan dibuka sekali | "DJIA, itu singkatannya apa ya, Dow Jones Industrial Average" |

Tidak dipakai: basically, literally, which is, so, anyway, at the end of the day.

Huruf miring: tegak di naskah lisan, post, dan utas. Miring di esai tulis yang terbit sebagai artikel, pada penyebutan pertama saja.

## Humor

Takaran: 1-3 per esai. Letak: babak 2 dan 3, satu lagi boleh di babak 5 atau 8. Babak 7 tanpa humor. Kering, tanpa "wkwk", tanpa "haha", tanpa tanda seru.

| Jenis | Cara kerja | Contoh korpus |
|---|---|---|
| Nama kembar | Sebut nama, luruskan dengan orang lain yang namanya mirip dari dunia bola atau hiburan | "Bale, bukan Gareth Bale pemain bola, Christian Bale" |
| Jawaban palsu | Jawab pertanyaan sendiri dengan klaim absurd, ancam pembaca yang percaya, batalkan | "Karena gue warga negara Amerika ... Lu kalau percaya, gua tabok lu. Ini becanda ya, ntar ada yang percaya lagi." |
| Sentilan | Dari candaan, satu kalimat tentang kebiasaan kita, lalu perintah satu kata | "Kita emang lebih tertarik sama konspirasi daripada saintifik. Kurang-kurangin." |
| Diri sendiri orang ketiga | Nama lengkap penulis, "kecil", dua sifat mulia | "[nama penulis] kecil yang suci dan baik hati itu pun jadi sedikit mengerti." |
| Logika bocah | Alasan polos yang dipegang serius | "namanya aja udah Gore, coy. Kurang sangar apa." |
| Sifat manusia | Motif lembaga dijelaskan dengan satu kalimat sinis tentang manusia | "Karena emang dasarnya manusia itu rakus banget ya" |
| Lupa di tengah jalan | Berhenti mengingat kepanjangan, lalu lanjut | "DJIA, itu singkatannya apa ya, Dow Jones Industrial Average, nah ya itu" |

Sesudah celetukan lebih dari dua kalimat, kembali dengan "Oke dah, balik lagi." dan ulang kalimat terakhir sebelum celetukan.

Sumber memuat satu umpatan (disensor ASR) sebagai penutup lelucon. Tidak ditiru kecuali user memintanya.

## Angka

| Aturan | Contoh |
|---|---|
| Tiap klaim besar diberi angka, tiap angka diberi satuan dan waktu | "Pada tahun 2001 ... menurunkan suku bunga hingga satu persen" |
| Angka presisi untuk kasus, bulat untuk pengulangan | "sekitar 2,97 juta suara" lalu "bertambah 2,9 juta" |
| Angka langka diberi pembanding sejarah | "margin paling kecil dalam 176 tahun sejarah pemilu Amerika" |
| Tiga angka sejenis berurutan, lalu "dan seterusnya" | 55, 38, 29 elector |
| Angka hasil akhir berpasangan | "304 elector, sedangkan Hillary cuma dapat 227 elector" |
| Jarak waktu dihitungkan untuk pembaca | "tujuh tahun ke belakangnya", "Butuh 10 tahun buat Amerika", "20 tahun yang lalu, tepatnya pada tahun 2000" |
| Desimal koma, "persen" dan "juta" ditulis kata | "0,73 persen", "2,92 juta suara" |
| Tahun selalu didahului "Pada tahun", "tahun", atau "Di tahun" | "Pada tahun 2015 Hollywood merilis ..." |
| Satu sampai sepuluh boleh ditulis huruf di kalimat cakap | "satu persen", "tujuh tahun", "tiga juta suara" |

Takaran: 9-30 angka per 1.000 kata. Rendah untuk kronologi, tinggi untuk penjelasan sistem. Tidak ada kutipan sumber di dalam isi. Sumber angka dicatat di luar esai, lihat `SKILL.md`.

## Yang tidak ada di korpus

Ketiadaan ini sama pentingnya dengan ciri di atas.

| Tidak ada | Yang dilakukan sebagai gantinya |
|---|---|
| Salam pembuka, perkenalan nama, "balik lagi sama gue" | Kalimat pertama langsung isi |
| "Pada video kali ini kita akan membahas ...", daftar isi lisan | Tujuan disebut sebagai kebutuhan pembaca di babak 3 |
| Daftar "ada tiga alasan: pertama ..." | Rantai sebab-akibat dengan "Nah", "Jadi", "Tapi" |
| Kutipan sumber, nama jurnal, "menurut data" | Angka ditegaskan langsung |
| Kalimat hikmah, ajakan moral, ringkasan ulang | Pertanyaan terbuka, lalu pamit |
| Kata sambung baku antarkalimat | Lihat tabel pembuka kalimat |
| Anak kalimat bertingkat lebih dari dua | Dipecah jadi kalimat pendek berantai |
| Keraguan berlapis ("mungkin bisa jadi kira-kira") | "mungkin" sekali, untuk hal yang memang tidak pasti |
| Sinonim bergantian untuk satu istilah | Istilah yang sama diulang |
| Tanda seru, huruf kapital untuk teriak, emoji | Penekanan lewat gema dan stakato |
| Bahasa gaul yang cepat basi, singkatan chat | Ragam cakap Jakarta yang stabil |
| Kalimat gagap dan pengisi beruntun | Satu "apa ya" per esai paling banyak. Di B8 ada gagap asli ("terus juga udah, apa, inilah"), itu kecelakaan lisan dan tidak ditiru. |
