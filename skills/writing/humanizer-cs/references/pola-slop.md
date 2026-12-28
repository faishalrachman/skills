# Pola slop dan perbaikannya

L = pola Indonesia, E = pola Inggris, C = khusus tulisan CS. Buang pola yang kosong, bukan setiap kemunculan katanya. Setiap bagian punya Do dan Don't.

## A. Pembuka dan penutup

| Do | Don't |
|---|---|
| Buka dengan masalah, data, atau situasi spesifik topik. | L: `Di era digital yang berkembang pesat ini...`, `Seiring perkembangan zaman...`, `Dewasa ini...` |
| | E: `In recent years, X has attracted increasing attention.`, `Large language models have revolutionized...` |
| Mulai langsung dari isi bagian. | `Bagian ini akan membahas...`, `In this section, we delve into...` |
| Tutup dengan temuan, keputusan, atau langkah berikutnya. Berhenti bila isi selesai. | `Secara keseluruhan`, `Kesimpulannya`, `Demikianlah`, `Semoga bermanfaat`, `In conclusion, X plays a vital role.` |
| Hapus jejak chat dari naskah. | `Tentu! Berikut...`, `Pertanyaan yang bagus`, `Let me know if you'd like...` |

Pengecualian: bagian `Kesimpulan` wajib ada di tesis dan paper. Isinya jawaban atas rumusan masalah, keterbatasan, dan saran spesifik, bukan ulangan seluruh bab.

## B. Staging

| Pola | Do | Don't |
|---|---|---|
| L/E: kontras kosong | Tulis fakta kedua langsung: "*Pipeline* ini mengubah *chunk* jadi *triple*." | `Ini bukan sekadar pipeline, melainkan fondasi...`, `It's not just a tool, it's an ecosystem.` |
| Kontras yang benar | Pertahankan bila mencegah salah tafsir: "Yang diukur *recall*, bukan *precision*." | Membuang kontras yang memang informasi. |
| Fragmen dramatis | Satukan dengan aksinya: "*Build* gagal tiga kali dalam sepuluh menit." | `Build gagal. Lagi. Dan lagi. Sepuluh menit.` |
| Tanya jawab sendiri | Jawab saja: "*Chunk* besar menurunkan *precision*." | `Hasilnya? Mengejutkan.`, `Mengapa ini penting? Karena...` |
| Kedalaman palsu | Sebut apa yang terjadi. | `Pada intinya`, `at its core`, `the real challenge is`, `yang sering terlewat` |
| Berdebat dengan siapa pun | Hapus keberatan yang tidak diajukan siapa-siapa. | `Banyak yang mengira X, padahal Y`, `I'm not saying X` |
| Colon reveal | Tulis klaimnya dalam kalimat biasa. | `Hasilnya: ...` sebagai drama di tiap paragraf. |

## C. Ritme

| Pola | Do | Don't |
|---|---|---|
| Triad paksa | Sebut hanya item yang masing-masing membawa informasi. | `efisien, scalable, dan robust`, `cepat, akurat, dan hemat`, `connection, collaboration, and community` |
| Pasangan refleks | Sebut satu masalah spesifik atau satu manfaat spesifik. | `tantangan dan peluang`, `di satu sisi... di sisi lain...` |
| Transisi beruntun | Pakai penanda hanya bila ada hubungan nyata: urutan, sebab, atau pertentangan. | `Selain itu... Lebih lanjut... Di sisi lain... Oleh karena itu...` di tiap kalimat. |
| Pembuka seragam | Gabung kalimat atau mulai dari aksinya. | `Penelitian ini... Penelitian ini... Penelitian ini...` |
| Pasif seragam | Pilih aktif atau pasif menurut fokus. Pasif wajar bila objek lebih penting. | Menghindari pasif hanya karena takut terdeteksi, atau memakai `Hal ini dilakukan...` beruntun. |
| Em dash | Titik atau koma. Maksimal satu em dash per dokumen. | Em dash sebagai penyambung universal. |
| Daftar bold | Prosa, bila label hanya mengulang isi. | `- **Search:** ...` `- **Export:** ...` untuk dua kalimat isi. |

Pengecualian: kolom tabel review paper (`Kelebihan`, `Kekurangan`) adalah struktur dokumen, bukan pasangan refleks.

## D. Inflasi dan otoritas pinjaman

| Do | Don't |
|---|---|
| Sebut fungsi dan angka. | L: `krusial`, `signifikan` (tanpa uji), `lanskap`, `ekosistem`, `sinergi`, `holistik`, `komprehensif`, `inovatif`, `solusi`, `hiruk pikuk`, `tonggak`, `memanfaatkan`, `mengoptimalkan`, `pemanfaatan` |
| | E: `leverage`, `seamless`, `robust`, `delve`, `crucial`, `pivotal`, `landscape`, `paradigm`, `cutting-edge`, `comprehensive`, `novel` (tanpa pembanding), `game-changer`, `unlock`, `empower`, `streamline`, `harness`, `testament`, `tapestry` |
| Sebut akibat nyata. | `menandai tonggak penting`, `revolusioner`, `a testament to` |
| Satukan fakta dan interpretasi bila fakta cukup menjelaskan. | Klausa tempelan: `..., menyoroti pentingnya X`, `..., highlighting the importance of X`, `menegaskan`, `mencerminkan` |
| Sebut sumber, atau buang klaimnya. | `Para ahli sepakat`, `banyak studi menunjukkan`, `studies show` |
| Pakai kata kerja sederhana: `adalah`, `punya`, `memakai`, `is`, `has`. | `berfungsi sebagai`, `merupakan salah satu... yang paling...`, `serves as`, `boasts` |

Pengecualian: pertahankan kata bila itu istilah teknis atau punya arti harfiah. `robust` dalam "robust statistics" dan `signifikan` dengan nilai `p` tercantum adalah istilah, bukan slop.

## E. Khusus tulisan CS

| Pola | Do | Don't |
|---|---|---|
| Klaim performa tanpa angka | Sebut metrik, dataset, baseline, selisih, dan uji: "nDCG@10 naik dari [x] ke [y] pada [dataset] (n = [N] *query*)". Bila belum ada, tulis `[isi: ...]`. | `jauh lebih cepat`, `significantly outperforms`, `meningkatkan akurasi secara signifikan` |
| Sifat tanpa ukuran | Ukur: "p95 *latency* 120 ms pada 1.000 *request*/detik". | `scalable`, `efficient`, `robust`, `generalizable` tanpa angka |
| `State-of-the-art` | Sebut sistem pembanding dan tabelnya. | `state-of-the-art` sebagai label kebesaran |
| Eksperimen ekstensif | Sebut jumlah dan jenisnya: "tiga dataset, lima *seed*". | `extensive experiments demonstrate`, `eksperimen ekstensif membuktikan` |
| Kontribusi dipaksa tiga | Tulis hanya kontribusi yang ada, satu atau dua tidak masalah. | Tiga butir kontribusi yang saling menggandakan |
| Menerjemahkan istilah | Biarkan istilah Inggris (lihat `istilah-cs.md`). | `jaringan saraf tiruan`, `pembelajaran mesin`, `tembolok`, `galat` |
| Nominalisasi | "melatih model", "menguji baseline", "menjalankan *query*" | `melakukan pelatihan terhadap model`, `melakukan pengujian terhadap baseline` |
| `Di mana` relatif | "sistem yang memproses *query*", "tempat *query* diproses" | `sistem di mana query diproses` |
| `Dapat dilihat bahwa` | Nyatakan temuannya: "*Recall* turun pada *query* multi-pasal." | `Dapat dilihat bahwa recall mengalami penurunan...` |
| Menjelaskan yang pembaca tahu | Langsung ke yang baru: "*Index* diperbarui tiap malam." | Mendefinisikan API, cache, atau backprop untuk pembaca CS. |
| README bergaya brosur | "FastGraph adalah *library* untuk memuat *graph* dari file RDF." lalu perintah instalasi. | `Welcome to...`, `powerful, flexible, blazing-fast`, `as easy as 1-2-3`, emoji pembuka judul |
| Hedge bertumpuk | Satu penanda yang jujur: "mungkin", "tampaknya". | `mungkin dapat cenderung`, `could potentially perhaps` |
| Rujukan kabur | Sebut bendanya: "Hasil *retrieval* itu...". | `hal ini`, `tersebut`, `-nya` beruntun dengan dua kandidat rujukan |

## F. Jangan menukar slop dengan slop

Larangan yang dipatuhi mekanis melahirkan pola baru di sebelahnya.

| Don't | Gantinya yang juga salah |
|---|---|
| Menghapus em dash | Titik dua pengumuman di tiap paragraf |
| Menghapus `bukan sekadar X, melainkan Y` | `X. Bukan Y.` |
| Mengganti `krusial` | `vital`, `esensial`, `fundamental` |
| Menghapus pembuka klise | Pertanyaan retoris seragam |
| Menghapus transisi | Rentetan kalimat pendek dramatis |

Bentuk kalimat apa pun yang muncul tiga kali terbaca sebagai pola. Sebaliknya, jangan memburu yang bukan slop: tata bahasa rapi, kata sederhana, satu hedge jujur, dan konvensi genre.

## G. Jangan lakukan ini sama sekali

- Menyisipkan typo, slang, atau pengalaman pribadi rekaan agar tampak manusia.
- Memburu burstiness atau menyetel panjang kalimat agar lolos detektor. Kalimat paling banyak sekitar 20 kata (`Writing Style.md`), bukan diacak.
- Mengklaim sebuah pola pasti ciri model tertentu atau pasti tanda tulisan AI.
- Menambah fakta, angka, nama, atau sitasi yang tidak ada di teks asli.
