# Contoh sebelum dan sesudah

Semua contoh buatan. Nama paper, library, dan angka fiktif. Tanda `[isi: ...]` berarti penulis harus mengisi dari datanya sendiri.

Huruf miring: contoh 1, contoh 2, dan kutipan ketiga di contoh 9 bergaya `docs/thesis-law/`, jadi tegak. Contoh 7 berbahasa Inggris, contoh 8 sebagian perintah, dan contoh 10 berupa chat. Sisanya dokumen Indonesia biasa, jadi istilah Inggris dimiringkan.

## 1. Latar belakang tesis

**Sebelum**
> Di era digital yang berkembang pesat ini, pemanfaatan kecerdasan buatan dalam bidang hukum menjadi sangat krusial. Sistem pencarian pasal yang robust dan scalable merupakan salah satu kebutuhan utama untuk meningkatkan efisiensi peradilan.

**Sesudah**
> Hakim menyebut pasal di pertimbangan hukum, tetapi tidak ada cara otomatis untuk menemukan ketentuan yang relevan dari uraian fakta. Tesis ini menguji apakah graph retrieval dari teks peraturan menemukan pasal itu lebih baik daripada BM25 dan dense retrieval.

Do: mulai dari masalah, sebut metode pembanding. Don't: era, `krusial`, `robust dan scalable`, "meningkatkan efisiensi" tanpa ukuran.

## 2. Sel review paper (Kelebihan)

**Sebelum**
> Paper ini menawarkan pendekatan inovatif dan komprehensif yang memanfaatkan knowledge graph untuk meningkatkan akurasi secara signifikan, sehingga menjadi tonggak penting dalam legal AI.

**Sesudah**
> Menggunakan knowledge graph dari teks peraturan sebagai index; akurasi naik 6.1 poin terhadap BM25 pada 500 query; tidak ada ablation yang memisahkan efek graph dari efek teks tambahan.

Do: frasa, kata kerja impersonal, angka dengan konteks, penilaian metodologis. Don't: pujian, `signifikan` tanpa uji, ringkasan isi.

## 3. Terjemahan paksa

**Sebelum**
> Model pembelajaran mesin dilatih menggunakan himpunan data pelatihan, lalu hasilnya disimpan ke dalam tembolok pada peladen agar waktu tunggu berkurang.

**Sesudah**
> Model *machine learning* di-*train* dengan *training set*, lalu hasilnya disimpan di *cache* pada server supaya *latency* turun.

Do: istilah CS Inggris dan miring, `di-*train*`. Don't: padanan buku teks.

## 4. Nominalisasi dan `di mana`

**Sebelum**
> Tim melakukan implementasi terhadap pipeline di mana query diproses, kemudian dapat dilihat bahwa terjadi penurunan recall.

**Sesudah**
> Tim menerapkan *pipeline* yang memproses *query*. *Recall* turun.

Bila ada angka: "*Recall* turun dari [isi: x] ke [isi: y] pada [isi: dataset]."

## 5. Staging dan fragmen

**Sebelum**
> Ini bukan sekadar chunking. Ini fondasi seluruh pipeline. Dan hasilnya? Luar biasa.

**Sesudah**
> Ukuran *chunk* menentukan unit yang bisa di-*retrieve*, jadi ukuran itu mengubah *recall* dan *precision*.

## 6. Klaim performa

**Sebelum**
> Metode kami secara signifikan mengungguli baseline dan jauh lebih efisien.

**Sesudah**
> Metode ini mengungguli BM25 pada nDCG@10 ([isi: x] vs [isi: y], n = [isi: N] *query*, [isi: uji]) dan [isi: z] kali lebih cepat pada [isi: *hardware*].

Jangan mengarang angka. Bila datanya belum ada, penanda dibiarkan.

## 7. Prosa Inggris

**Sebelum**
> In this paper, we delve into a novel and robust framework that seamlessly leverages LLMs to unlock comprehensive insights, paving the way for the future of retrieval.

**Sesudah**
> We build a retrieval pipeline that uses an LLM to extract the elements of each provision, then index them with BM25 and dense embeddings. [isi: headline result with metric, dataset, and baseline.]

## 8. README

**Sebelum**
> Welcome to FastGraph! A powerful, flexible, and blazing-fast library that makes graph processing a breeze. Getting started is as easy as 1-2-3!

**Sesudah**
> FastGraph adalah *library* untuk memuat *graph* dari file RDF. Instal dengan `pip install fastgraph`, lalu jalankan `fastgraph load data.ttl`.

## 9. Jangan diubah

Kontras yang benar, kutipan, dan istilah teknis dipertahankan.

> Tenggatnya Jumat, bukan Senin.

> Kami tidak menghapus *backup*. Kami menghapus *encryption key*.

> Pada query multi-hop, 13.6% query hanya benar lewat GraphRAG dan 11.6% hanya lewat RAG.

Alasan: kontras mencegah salah tafsir, dan angka dengan konteks sudah spesifik.

## 10. Register santai

**Sebelum**
> Sebagai kesimpulan, model tersebut telah berhasil di-deploy dengan sangat baik dan semoga bermanfaat bagi kita semua!

**Sesudah**
> Modelnya udah ke-deploy, tinggal nunggu feedback dari tim.

Hanya dipakai bila register santai memang suara penulis. Di tesis, tulis: "Model di-deploy pada [isi: tanggal]."
