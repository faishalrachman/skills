# Korpus: rekonstruksi dua naskah sumber

Dua video Docuvlog (Ferry Irwandi, 2020). Subtitle aslinya hasil ASR otomatis, banyak salah dengar. File mentah ada di `sumber/`. Teks di bawah adalah rekonstruksi untuk dipelajari, bukan transkrip resmi.

| Kode | Video | File mentah | Durasi | Kata (ASR) | Tempo |
|---|---|---|---|---|---|
| A | Ketika ekonomi USA hancur karena KPR | `sumber/kpr-downsub.srt` | 5:59 | 854 | 143 kata/menit |
| B | Penjelasan sistem pemilu Amerika (electoral college) | `sumber/pemilu-transcriptguru.srt` | 7:30 | 978 | 132 kata/menit |

File ketiga yang diunggah (NoteGPT) berisi teks yang sama persis dengan `kpr-downsub.srt`, hanya cap waktunya dibulatkan. Tidak disimpan.

Notasi:
- `{kata}`: rekonstruksi dari ASR yang rusak. Tingkat yakin ada di tabel paling bawah.
- `{sapaan}`: sapaan satu suku kata di ujung klausa. ASR menulisnya "Pak" (11 kali) dan "Boy" (2 kali). Kata aslinya tidak bisa dipastikan dari subtitle, jadi dijadikan parameter `sapaan=` saat skill dipakai.
- `[...]`: bagian yang hilang di subtitle (bumper, klip film, musik, atau ASR tidak terbaca).
- Tanda baca dan pemenggalan paragraf adalah keputusan rekonstruksi. Sumbernya lisan.

Baca korpus ini sebelum menulis. Aturan di `anatomi.md` dan `suara.md` diturunkan dari sini, dan kalau aturan terasa bertentangan dengan korpus, korpus yang benar.

## A. Ketika ekonomi USA hancur karena KPR

### A1. Kalimat pembuka (00:03-00:10)

> Nggak ada satupun negara di dunia ini [...] yang bener-bener bebas dari ancaman krisis. Termasuk yang terkuat, Amerika Serikat.

[bumper 00:10-00:20]

### A2. Pintu masuk: film (00:20-00:33)

> Pada tahun 2015 Hollywood {merilis} sebuah film yang luar biasa, namanya {The Big Short}. Dibintangin sama {Bale, bukan Gareth Bale pemain bola, Christian Bale}, {Brad Pitt}, {Steve Carell}, and many more. Film ini mendapatkan respon positif dari masyarakat, pasar, maupun kritikus film.

### A3. Posisi dan tujuan (00:33-00:56)

> Bagi gua sendiri film ini sangat luar biasa. Berhubung gua kebetulan punya latar belakang pendidikan ekonomi dan bekerja di bidang ekonomi dan keuangan, itu ngasih nilai plus waktu nonton film ini. Tapi gue sadar, {nggak semua orang} bisa benar-benar puas sama film ini, karena {mungkin} kagak ngerti latar belakangnya gimana. {Makanya} konten ini gua bikin buat teman-teman yang mungkin belum nonton {The Big Short}, ataupun pengen nonton dua kali supaya dapat experience yang lebih optimal.

### A4. Akar masalah (00:56-01:30)

> Pada tahun 2007-2008 Amerika Serikat dihantam resesi ekonomi yang begitu hebat, dan resesi ini {memicu} krisis ekonomi global. Penyebabnya itu enggak instan. Ini diawali sama rentetan peristiwa yang terjadi tujuh tahun ke belakangnya, dimulai pada tahun 2001.
>
> Pada tahun 2001 Bank Sentral Amerika, {The Fed}, itu mengeluarkan paket kebijakan ekonomi dengan menurunkan suku bunga hingga satu persen. Nah, ketika {The Fed} menurunkan suku bunga sampai satu persen, jelas ini berpengaruh pada tingkat suku bunga di perbankan. Jadi stimulus buat masyarakat Amerika Serikat buat ngajuin KPR ataupun kredit usaha, karena cicilannya jadi murah, ya kan.

### A5. Aktor dan motif (01:30-02:19)

> Nah, {Lehman Brothers}, salah satu bank investasi terbesar di Amerika saat itu, melihat potensi besar di sini. Jadi proses bisnis mereka fokus pada development properti. Artinya mereka fokus pada pengembangan program pengajuan KPR, gitu. Hasilnya sukses besar.
>
> Enggak cukup sampai di situ. Karena {emang dasarnya} manusia itu rakus banget ya, {Lehman Brothers} pingin menggandakan lagi keuntungannya. Mereka {ngeluarin} program kebijakan {KPR} buat masyarakat berpendapatan rendah dan tidak tetap, {subprime mortgage}. Masyarakat berpendapatan rendah tadi, yang sebelumnya sulit banget untuk ngajuin kredit rumah, oleh {Lehman Brothers} {difasilitasi}, gitu, dengan bunga yang sedikit lebih tinggi daripada yang biasa. Kalaupun nanti {mereka} itu gagal bayar, rumahnya akan disita. {Terus} rumah yang disita itu dilempar lagi sama {Lehman Brothers} di pasar. Jadi ya, menurut mereka, ya ini nggak ada ruginya sama sekali.

### A6. Mekanisme (02:19-02:47)

> {Kenapa Lehman Brothers} bisa begitu yakin? Karena pasar properti waktu itu begitu kuat, {sapaan}, di Amerika. {Gambarannya} gini, {sapaan}. Jadi pasar KPR itu punya surat berharga, namanya MBS. Semakin tumbuh properti, maka nilai MBS ini semakin tinggi. {Artinya} ketika lu pegang {MBS} saat itu, ya lu {untung} besar. Itu nilai MBS pun mendapat peringkat {triple A} dari lembaga penilai kesehatan kredit, yaitu {S&P}. Jadi orang-orang lihat bisnis properti saat itu sangat-sangat menjanjikan. Bahkan {The Fed} pun mengamini itu.

### A7. Titik balik (02:47-03:26)

> Tapi ada satu orang yang namanya Michael {Burry}, {dan} ada beberapa orang yang lain, menyadari satu kejanggalan besar di sini.
>
> {Burry} berpendapat bahwa properti yang terlihat sangat kuat saat itu, itu justru bisa jadi sumber petaka ekonomi Amerika Serikat. {Dan} langkah yang diambil setelah itu sangat-sangat mengejutkan, {sapaan}. Dia membeli asuransi dari surat berharga {MBS}, yang dikenal dengan nama credit default swap. {Artinya} dia melawan pasar properti. Maka semakin tinggi harga properti, ia semakin rugi. Tapi ketika properti itu turun, dia bakal semakin {untung}.
>
> Jelas {langkah Burry} ini {diketawain} banyak orang, {sapaan}. Dia bahkan dianggap orang gila saat itu. Tapi setelahnya, apa yang diprediksi {Burry} mulai mendekati kenyataan.

[klip film 03:26-03:47]

### A8. Runtuh (03:47-04:55)

> [...] untuk mengendalikan inflasi, dan jelas ini berpengaruh besar pada cicilan KPR. Imbasnya, masyarakat kategori {subprime mortgage} adalah yang pertama menyatakan ketidaksanggupan membayar cicilan rumah.
>
> Waktu itu kan developer banyak banget tuh yang bikin perumahan baru. Rumah yang banyak gede-gede itu {nggak laku}, {sapaan}, karena orang-orang gak mampu bayar lagi, karena cicilan KPR {naik, kan}. Jadi kombinasi antara gagal kredit, rumah yang melimpah tapi nggak dibeli orang, sama rumah sitaan-sitaan bank itu menyebabkan pasar properti di Amerika Serikat mengalami yang namanya {bubble} atau {gelembung}. Kurva permintaan-penawarannya kacau, {sapaan}. Barang banyak tapi nggak ada yang beli. Harga properti pun jadi turun, {ya} kan.
>
> Nah, di situlah titik awal bencana {perekonomian} Amerika Serikat. Kredit mandek. Rumah disita. Rumah dilempar ke pasar. Enggak ada yang beli. Amerika banjir properti.
>
> Jelas semua rentetan ini menyebabkan {Lehman Brothers}, yang tadinya salah satu bank investasi terbesar di Amerika Serikat, {collapse}. Apa yang diprediksi sama {Burry} tadi menjadi kenyataan. {Burry} pun untung besar. Dan yang investasi di credit default swap {itu} enggak cuma {Burry}, tapi ada beberapa orang lain. Nah, inilah yang diangkat sebagai cerita di film The Big Short.

### A9. Skala (04:55-05:38)

> Jatuhnya {Lehman Brothers} ini impactnya sangat-sangat besar bagi perekonomian Amerika Serikat. Sebesar apa? Coba kalian bayangin {bank sekelas} Mandiri ataupun {BNI} itu sekarang bangkrut. Apa dampaknya pada perekonomian Indonesia? Itulah yang terjadi di Amerika saat itu.
>
> {Wall Street chaos}, {sapaan}. {DJIA}, itu singkatannya apa ya, Dow Jones Industrial Average, nah ya itu, turun sampai {300-an}. Angka pengangguran meningkat drastis sampai 7,2 {persen}. Dan kekacauan ini merambat ke seluruh penjuru dunia, termasuk Indonesia. {Ya nggak} aneh, Amerika kan sentral perekonomian dunia. Ya ketika Amerika yang gede itu goyang, jelas {efeknya} berpengaruh pada kondisi perekonomian global. Butuh 10 tahun buat Amerika untuk benar-benar pulih dari situasi ini.

### A10. Penutup (05:38-05:51)

> Lalu pertanyaannya, apakah kondisi serupa akan terjadi di Indonesia? Kita bahas di konten selanjutnya.
>
> Sekian dari gua. Semoga video ini bermanfaat, dan jangan lupa subscribe.

## B. Penjelasan sistem pemilu Amerika

### B1. Kalimat pembuka: peristiwa bertanggal (00:03-00:14)

> {Tanggal} 3 November 2020 Amerika Serikat akan menyelenggarakan pemilihan presiden. Kandidatnya ya {petahana} dari Republik, {Trump}, sama {penantangnya} dari Demokrat, [...].

[bumper 00:14-00:29. ASR menulis "Jokowi dan Prabowo Razer headset" di rentang ini. Tidak bisa dipastikan apakah itu nama kandidat yang salah dengar atau celetukan perbandingan, jadi tidak dipakai sebagai bukti.]

### B2. Paradoks (00:29-01:24)

> Karena namanya kontestasi politik ya, itu nggak bisa ditebak. Dinamis. Apapun bisa terjadi, gitu loh. Bahkan kemungkinan tergila yang pernah dibayangkan orang pun bisa jadi kenyataan. Tahun 2015, siapa yang bayangin coba, orang kayak Trump bisa bener-bener jadi presiden? {Setahun} setelahnya, kejadian.
>
> [...] {Yang nggak} kurang gila: dari jumlah suara, sebenarnya {Trump itu kalah}, {selisih} tiga juta suara. [...] {Tapi dia tetap} jadi presiden. Ya karena electoral system. Electoral college.

### B3. Posisi, humor, anekdot (01:24-03:00)

> Mungkin buat warga non-Amerika ya, atau {bahkan} buat mereka yang tinggal di Amerika, memahami cara kerja sistem ini mungkin adalah {hal yang sulit} ya, karena emang {rumit}, gitu loh. Nah, kebetulan gue sedikit paham nih.
>
> Kenapa gua bisa paham? {Karena gue} warga negara Amerika, {sapaan}. {Gue ini agen CIA yang} sekarang lagi tugas spionase di Indonesia. Lu kalau percaya, gua tabok lu. Ini becanda ya, {ntar ada yang} percaya lagi. Kita {emang} lebih tertarik sama konspirasi daripada saintifik. Kurang-kurangin.
>
> Oke dah, balik lagi. Kenapa gue bisa paham? Karena {20} tahun yang lalu, tepatnya pada tahun {2000}, usia gua masih [...] tahun ya, itu kan lagi ada pemilu di Amerika tuh. Isi berita itu semua. Kebetulan dari kecil gue {emang} suka nonton berita. Kenapa {gue} suka nonton berita? Karena bokap gue selalu ngajak gua {nonton}, gitu loh. Kayak mau gak mau gue juga ikut nonton, lama-lama jadi suka ya.
>
> Nah, di tahun 2000 itu Amerika mengadakan pemilu ya, dan kandidat presiden waktu itu {Al Gore} sama {George W. Bush}, Bush Junior. Di tahun itu {gue nanya} ke bokap gua, "Pak, kenapa {Bush} yang menang ya? Kenapa bukan {Al Gore} ya? Apa warga Amerika {emang} lebih suka sama {Bush} ketimbang {Al Gore}?"
>
> Kenapa {gue nanya gitu}? Karena Al Gore di mata gue tuh {oke} bangetlah. Ganteng, karismatik, gitu ya. Kayak namanya aja udah {Gore}, {sapaan}. Kurang sangar {apa}.
>
> Karena bokap gue ini dosen hukum tata negara, jadi dia dengan fasih menceritakan ke gua perihal electoral college ini. Jadi Ferry Irwandi kecil yang suci dan baik hati itu pun jadi sedikit mengerti. [umpatan, disensor ASR] {20} tahun yang lalu itulah {yang} nyampe {ke} gue, {dan} gue ceritain {ke kalian} sekarang.

### B4. Titik pijak Indonesia, lalu kontras (03:00-03:30)

> Di Indonesia kita melaksanakan apa yang dikenal sebagai pemilu langsung. Artinya setiap warga negara Indonesia punya hak untuk memilih calon presiden mana yang pengen mereka dukung, dan calon presiden yang mendapatkan suara paling banyak, itulah yang keluar sebagai pemenang.
>
> Tapi di Amerika mainnya gak gitu, {sapaan}. Di Amerika, ketika seorang warga negara Amerika masuk ke bilik suara, yang mereka pilih sebenarnya bukan presiden, tapi anggota {electoral college}, {yang} disebut dengan {elector}.

### B5. Mekanisme (03:30-04:28)

> Jadi ada 538 {elector} di seluruh Amerika Serikat yang tersebar di 51 negara {bagian}. Di setiap negara bagian jumlah {elector} ini beda-beda, {sapaan}, bergantung sama populasi di negara bagian tersebut. Semakin banyak populasinya, maka semakin banyak pula {elector-nya}. {California} itu punya 55 elector, karena populasinya banyak di situ kan. {Di Texas} itu ada 38 {elector}, di New York ada 29 {elector}, dan seterusnya.
>
> Dan 538 {elector} inilah yang punya hak untuk menentukan siapa presiden Amerika selanjutnya. Siapa yang berhasil mengumpulkan lebih dari 270 {elector} akan keluar sebagai pemenangnya. Jadi ya, presiden Amerika itu ditentukan sama 538 {elector} itu aja.
>
> Walaupun gue bilang {gitu} ya, sebenarnya ketika pemilu Amerika telah dilaksanakan dan hasilnya telah dikalkulasikan, {orang-orang} bakal langsung tahu siapa presiden Amerika selanjutnya. Elector itu diusung partai, {sapaan}, dan sudah jadi ketentuan bagi {elector} untuk memilih presiden yang diusung sama {partai} mereka tuh. Jadi ya, bisa dibilang rapatnya elector setelah pemilu itu sifatnya formalitas.

### B6. Yang menarik (04:28-04:57)

> Nah, yang menarik adalah hampir semua negara bagian {di Amerika} Serikat itu menganut sistem {winner-take-all}. Artinya setiap partai yang menang di suatu negara bagian, {walaupun} kemenangannya itu cuma satu suara, itu punya hak untuk mengklaim seluruh suara di negara bagian tersebut.
>
> Misalnya Republik menang di California, selisih suara menangnya cuma satu. Artinya 55 jatah elector di California itu punya Republik. Dan suara yang kalah, sebanyak apapun itu, ya udah, dianggap hangus atau {nol}.

### B7. Kasus berangka (04:57-06:03)

> {Biar} lebih gampang dipahami, kita coba ambil contoh kasus tahun 2016 di negara bagian Pennsylvania. {Di situ} peristiwa langka terjadi. {Trump keluar} sebagai pemenang dengan {margin} 0,73 {persen}. Itu {margin} paling kecil dalam 176 tahun sejarah pemilu Amerika. Waktu itu {Trump} dapat sekitar 2,97 juta suara dan {Hillary} dapat 2,92 juta suara. Ini kan tipis banget ya. Tipis banget.
>
> Kalau kita pakai sistem di Indonesia, artinya kantong suara {Trump} bertambah 2,9 juta, {dan} suara {Hillary bertambah} 2,{9} juta, ya kan. {Tapi karena} sistem {winner-take-all} tadi, walaupun Trump cuma menang 0,73 persen dari {Hillary}, dia berhak mengklaim seluruh suara di Pennsylvania. Artinya dia dapat 20 {elector di} sana, sedangkan {Hillary nol}.
>
> {Dan} 20 {elector} Pennsylvania itu nanti {dijumlahin} sama {total elector} lain dari negara bagian di mana Donald Trump menang. Akhirnya setelah dijumlahkan, Donald Trump dapat 304 {elector}, sedangkan {Hillary} cuma dapat 227 {elector}. Makanya {si Trump} itu menang.

### B8. Pelebaran (06:03-06:50)

> {Hillary} di {pemilu} tahun 2016 itu menang di daerah-daerah yang maju, daerah-daerah yang padat penduduk, daerah-daerah yang sebenarnya populasinya gede. Kayak di California itu [...], {di New York Hillary} menang. Itu kan masyarakatnya, {katakanlah}, udah berpikiran maju, terus juga udah, {apa}, inilah, ya udah teredukasi dengan baik, gitu.
>
> Tapi di negara-negara bagian lain yang relatif lebih tertinggal, di mana masyarakatnya masih [...]. Enggak cuma di Indonesia, di Amerika pun ya kesenjangan {itu} juga masih ada, gitu. Itu {Trump} menang besar, {sapaan}. Mendominasi. Jadi ya udah, karena alasan kayak gitulah {dia} bisa jadi presiden, {walaupun secara} jumlah suara {kalah} [...].

### B9. Implikasi (06:50-07:21)

> Nah, di situ kita lihat, ini memang jelas berbeda dari pendekatan politik yang ada di Indonesia. Ketimbang {kampanye} ke mana-mana, rata-rata kandidat di Amerika itu lebih fokus kepada negara-negara bagian yang mereka anggap punya [...] di Pennsylvania.
>
> Jadi ya, bisa dibilang mungkin {Hillary} itu jauh lebih populer, jauh lebih [...], jauh lebih dicintai masyarakat. Tapi mau gak mau kita harus [...]. Jadi ya udah [...].

### B10. Penutup (07:21-07:30)

> {Sekian Docuvlog} kali ini. Semoga konten ini {bermanfaat}. Sampai jumpa di {Docuvlog} selanjutnya. Jangan lupa subscribe ya.

## Tabel rekonstruksi

Yakin tinggi: konteks hanya mengizinkan satu bacaan. Sedang: bacaan paling masuk akal. Rendah: tebakan, jangan dijadikan dasar aturan.

| Lokasi | ASR | Rekonstruksi | Yakin |
|---|---|---|---|
| A1 | "rambut yang bener bebas" | "[...] yang bener-bener bebas" | sedang (kata sebelum "yang" tidak terbaca) |
| A2 | "Hollywood Mari sebuah film" | "Hollywood merilis sebuah film" | sedang |
| A2 | "namanya bijak" | "namanya The Big Short" | tinggi (disebut utuh di A8) |
| A2 | "Yetno bukan Gmail pemain bola christiandl" | "Bale, bukan Gareth Bale pemain bola, Christian Bale" | sedang (pola "bukan ... pemain bola" jelas, urutan kata tidak) |
| A2 | "berarti Spike roll" | "Brad Pitt, Steve Carell" | sedang |
| A3 | "gue bisa benar-benar puas ... karena gua kagak ngerti" | "nggak semua orang bisa ... karena mungkin kagak ngerti" | sedang (makna jelas dari kalimat sesudahnya) |
| A3 | "Gimana kalau yang nggak konten ini" | "gimana. Makanya konten ini" | sedang |
| A3 | "belum nonton lebih chord" | "belum nonton The Big Short" | tinggi |
| A4 | "Resesi ini cukup krisis ekonomi global" | "resesi ini memicu krisis ekonomi global" | sedang |
| A4, A6 | "David" | "The Fed" | tinggi |
| A5, A8, A9 | "lemon traders", "lama Brothers", "lemon thader", "Palembang belajar", "lemon protes" | "Lehman Brothers" | tinggi |
| A5 | "karena hebatnya manusia itu rakus banget ya memang berhadas pingin" | "Karena emang dasarnya manusia itu rakus banget ya, Lehman Brothers pingin" | sedang |
| A5 | "mereka pengeluarannya program kebijakan save er" | "Mereka ngeluarin program kebijakan KPR" | rendah |
| A5, A8 | "Supreme OTG", "Supreme worth" | "subprime mortgage" | tinggi |
| A5 | "di indikasi gitu" | "difasilitasi, gitu" | rendah |
| A6 | "gambar hanya gini" | "Gambarannya gini" | tinggi |
| A6, A7 | "hatinya" | "Artinya" | tinggi |
| A6 | "pegang India", "lu untuk besar" | "pegang MBS", "lu untung besar" | tinggi |
| A6 | "peringkat Ripley ... yaitu SMP" | "peringkat triple A ... yaitu S&P" | tinggi |
| A7, A8 | "Blurry", "Duri" | "Burry" | tinggi |
| A7 | "terlangkah" | "Dan langkah" | sedang |
| A7 | "surat berharga Emis" | "surat berharga MBS" | tinggi |
| A7 | "langka Blurry ini diketahui banyak orang" | "langkah Burry ini diketawain banyak orang" | sedang |
| A8 | "cicilan KPR Nike akan" | "cicilan KPR naik, kan" | tinggi |
| A8 | "Babel atau kembung" | "bubble atau gelembung" | sedang |
| A8 | "bencana Recon om Ian" | "bencana perekonomian" | tinggi |
| A8 | "collects" | "collapse" | tinggi |
| A9 | "file kelas Mandiri ataupun Deni" | "bank sekelas Mandiri ataupun BNI" | sedang |
| A9 | "world with kaos" | "Wall Street chaos" | sedang |
| A9 | "BJ itu singkatannya apa ya" | "DJIA, itu singkatannya apa ya" | sedang |
| A9 | "turun sampai 300n" | "turun sampai 300-an" | rendah (satuan tidak terbaca) |
| A9 | "yaitu aneh" | "Ya nggak aneh" | sedang |
| A9 | "jelas remotenya" | "jelas efeknya" | rendah |
| B1 | "MP3 November 2020" | "Tanggal 3 November 2020" | tinggi |
| B1 | "pertahanan dari Republik kamu sama penontonnya" | "petahana dari Republik, Trump, sama penantangnya" | sedang |
| B2 | "tahun setelahnya kejadian" | "Setahun setelahnya, kejadian" | sedang |
| B2 | "waktra Mini itu karena telah selesai tiga juta suara" | "Trump itu kalah, selisih tiga juta suara" | sedang |
| B3 | "adalah pilih ya karena Emang bumi" | "adalah hal yang sulit ya, karena emang rumit" | rendah |
| B3 | "terjadi bahwa si e-trust sekarang lagi tugas spionase" | "Gue ini agen CIA yang sekarang lagi tugas spionase" | sedang ("si e-trust" = CIA) |
| B3 | "nyandeng percaya lagi" | "ntar ada yang percaya lagi" | sedang |
| B3 | "23 tahun yang lalu tepatnya pada tahun 2004" | "20 tahun yang lalu, tepatnya pada tahun 2000" | tinggi (video 2020, pemilu Bush lawan Gore, "di tahun 2000 itu" disebut sesudahnya) |
| B3 | "Kenapa kau suka" | "Kenapa gue suka" | tinggi |
| B3 | "al-bukhari sama yours demi Bush Junior" | "Al Gore sama George W. Bush, Bush Junior" | tinggi |
| B3 | "kenapa bus", "kabur", "Agus ketimbang aghori" | "Bush", "Al Gore", "Bush ketimbang Al Gore" | tinggi |
| B3 | "Kenapa bolanya ke" | "Kenapa gue nanya gitu" | sedang |
| B3 | "tuh Oi bangetlah" | "tuh oke bangetlah" | sedang |
| B3 | "namanya aja udah gue Pak Kurang sangar rapat" | "namanya aja udah Gore, {sapaan}. Kurang sangar apa." | sedang |
| B3 | "nyampein gue ceritain Kepala MAN sekarang" | "yang nyampe ke gue, dan gue ceritain ke kalian sekarang" | rendah |
| B4, B5 | "elektoral collection", "elektron", "laptop", "kolektor", "restore", "Factor", "Rektor" | "electoral college", "elector" | tinggi |
| B5 | "51 negara / Hai medis setiap negara bagian" | "51 negara bagian. Di setiap negara bagian" | sedang |
| B5 | "yaitu punya 55 elector", "biar ekstasi itu ada 38" | "California itu punya 55 elector", "Di Texas itu ada 38" | tinggi (jumlah elector 2020) |
| B5 | "orang tua bakal langsung tahu" | "orang-orang bakal langsung tahu" | sedang |
| B5 | "diusung sama free mereka" | "diusung sama partai mereka" | tinggi |
| B6, B7 | "minute girl", "biner tajadol" | "winner-take-all" | tinggi |
| B6 | "luar maupun kemenangannya" | "walaupun kemenangannya" | tinggi |
| B6 | "hangus atau no dia lebih gampang" | "hangus atau nol. Biar lebih gampang" | tinggi |
| B7 | "tolong luas sebagai pemenang dengan large 0,73 itu marugen" | "Trump keluar sebagai pemenang dengan margin 0,73 persen. Itu margin" | tinggi |
| B7 | "terang", "perang", "hillery", "Larry" | "Trump", "Hillary" | tinggi |
| B7 | "suara hillery bersama 2,2 juta" | "suara Hillary bertambah 2,9 juta" | sedang |
| B7 | "Kirana sistem" | "Tapi karena sistem" | sedang |
| B7 | "itu nanti di jumlahnya sama retalk elektron" | "itu nanti dijumlahin sama total elector" | sedang |
| B7 | "Makanya Si Boy itu menang" | "Makanya si Trump itu menang" | rendah ("Boy" bisa juga sapaan) |
| B8 | "kata-kata udah berpikiran maju" | "katakanlah, udah berpikiran maju" | sedang |
| B8 | "itu telah menang besar bak mendominasi" | "Itu Trump menang besar, {sapaan}. Mendominasi." | sedang |
| B9 | "ketimbang Papanya kemana-mana" | "Ketimbang kampanye ke mana-mana" | sedang |
| B10 | "itu si engkau Nasution docuflo kali ini semoga konten ini bapak" | "Sekian Docuvlog kali ini. Semoga konten ini bermanfaat." | sedang |
| B10 | "di goblok selanjutnya" | "di Docuvlog selanjutnya" | tinggi |
| semua | "Hai" di awal cue, "hai hai" di 00:00 | derau ASR dari musik, bukan salam | tinggi (muncul di tengah kalimat: "Hai itu nggak bisa ditebak") |

## Fakta di sumber yang tidak ditiru

Gaya ditiru, angka tidak. Beberapa angka di sumber longgar atau keliru bila dicek. Kalau topik yang sama ditulis ulang, angka diambil dari sumber primer, bukan dari korpus ini.

| Lokasi | Di sumber | Catatan |
|---|---|---|
| B5 | "51 negara bagian" | 50 negara bagian ditambah District of Columbia |
| B5 | "lebih dari 270 elector" | 270 sudah cukup (mayoritas dari 538) |
| A9 | "turun sampai 300-an", "pengangguran sampai 7,2" | satuan dan tanggal tidak disebut, tidak bisa dicek dari naskah |
| B7 | "2,9 juta" lalu "2,9 juta" | pembulatan lisan dari 2,97 dan 2,92 juta |
