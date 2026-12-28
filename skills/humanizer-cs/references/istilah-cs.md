# Istilah CS: biarkan Inggris

Aturan dasar: istilah CS tidak diterjemahkan dan tidak dikutip. Di dokumen Indonesia istilah Inggris dimiringkan (aturan `bahasa-skills` dan EYD), kecuali dokumen mengatur tegak. Kalimat contoh dalam tanda petik ditulis miring seperti di dokumen Indonesia biasa. Backtick menandai bentuk kata yang dibahas, bukan cara menulisnya.

## Uji dengar

Bayangkan dua engineer Indonesia berdiskusi di lab. Kalau mereka mengucapkan istilahnya dalam bahasa Inggris, tulis Inggris. Kalau padanan Indonesianya terdengar kaku atau hanya muncul di buku teks terjemahan, itu bukan pilihan.

| Do | Don't |
|---|---|
| "*Latency* naik karena *cache* di server kosong." | "Waktu tunggu naik karena tembolok pada peladen kosong." |
| "Model di-*train* pada *training set*, lalu dievaluasi di *test set*." | "Model dilatih pada himpunan data pelatihan, lalu dievaluasi pada himpunan data uji." |
| "*Query* dikirim ke *endpoint*, *response*-nya berupa JSON." | "Kueri dikirim ke titik akhir, tanggapannya berupa JSON." |

## Kata yang sudah jadi kosakata Indonesia

Larangan ini soal tidak menerjemahkan, bukan soal memaksa balik ke Inggris. Kata yang sudah umum dalam bahasa Indonesia dan sudah dipakai penulis tetap dipakai.

| Do | Don't |
|---|---|
| Biarkan `data`, `model`, `algoritma`, `sistem`, `aplikasi`, `eksperimen`, `analisis`, `halusinasi`, `bias` bila penulis memakainya. | Mengganti `halusinasi` jadi `hallucination` hanya karena "CS as-is". |
| Ikuti ejaan yang sudah dipakai dokumen (`ontologi` atau `ontology`), satu saja per dokumen. | Menyelang-nyelingkan `ontologi` dan `ontology` dalam satu dokumen. |
| Di `docs/thesis-law/`, pertahankan `dataset`, `metrik`, `skema`, `korpus`, `dokumen` (dari `AGENTS.MD`). | Menulis `schema` atau `metric` di dokumen tesis yang sudah memakai `skema` dan `metrik`. |

## Kelompok yang dibiarkan Inggris

Contoh, bukan daftar tertutup.

- **ML dan AI**: training, inference, fine-tuning, pretraining, embedding, token, prompt, context window, attention, transformer, loss, gradient, epoch, batch, checkpoint, overfitting, hyperparameter, feature, label, ground truth, baseline, ablation, benchmark, zero-shot, few-shot, neural network, machine learning, deep learning, NLP.
- **Retrieval dan evaluasi**: retrieval, reranking, chunking, indexing, query, ranking, recall, precision, F1, nDCG, MRR, top-k, hit rate, trade-off.
- **Software**: server, client, request, response, endpoint, API, deploy, commit, branch, merge, pull request, repo, library, framework, runtime, build, bug, debug, log, cache, thread, queue, pipeline, container, cloud, database, script, file, folder, path, link, error, exception, timeout, latency, throughput, bottleneck, refactor, release, dependency, config, setup, backend, frontend, open-source, source code.
- **Data dan graf**: knowledge graph, triple, node, edge, ontology, traversal, hop, schema (di luar dokumen tesis), parsing, preprocessing, tokenization.
- **Proses**: workflow, roadmap, stakeholder, deadline, feedback, review, meeting.

## Padanan yang dilarang (jangan tulis di kolom kiri)

| Padanan resmi (jangan) | Tulis |
|---|---|
| unduh, unggah | download, upload |
| berkas | file |
| tautan | link |
| peramban | browser |
| galat | error |
| tembolok | cache |
| peladen | server |
| perangkat lunak, perangkat keras | software, hardware |
| kata sandi, nama pengguna | password, username |
| pangkalan data, basis data | database |
| jaringan saraf tiruan | neural network |
| pembelajaran mesin, pembelajaran mendalam | machine learning, deep learning |
| kecerdasan buatan | AI (artificial intelligence saat pertama muncul bila perlu) |
| pemrosesan bahasa alami | NLP (natural language processing saat pertama muncul) |
| temu kembali informasi | information retrieval |
| himpunan data, kumpulan data | dataset |
| data latih, data uji | training set, test set |
| penyematan | embedding |
| tangkapan layar | screenshot |
| pintasan | shortcut |
| surel | email |
| luring, daring | offline, online |
| sumber terbuka, kode sumber | open-source, source code |
| antarmuka | interface (UI) |
| peta jalan, alur kerja | roadmap, workflow |
| pemangku kepentingan | stakeholder |

Pengecualian: kalau user atau dokumen sudah konsisten memakai padanan tertentu, atau teks yang dikutip memakainya, jangan diubah.

## Imbuhan dan klitik pada kata Inggris

| Situasi | Do | Don't |
|---|---|---|
| Pasif `di-` | `di-train`, `di-deploy`, `di-fine-tune`, `di-embed`, `di-parse` | `ditrain`, `dideploy`, `di train` |
| Aktif, ada verba Indonesia umum | Verba Indonesia + objek Inggris: "melatih model", "menjalankan *query*", "menguji *baseline*", "menyimpan *cache*" | Verba Inggris berimbuhan padahal verba Indonesia umum tersedia: `men-train` untuk "melatih" |
| Aktif, tanpa verba Indonesia setara | `me-`/`men-`/`meng-` dengan hubung: `me-retrieve`, `men-deploy`, `meng-commit`. Atau pasif `di-`, atau nomina: "setelah *deployment*". | Tanpa hubung: `meretrieve`, `mendeploy`, `mengcommit` |
| Aktif santai | `nge-train`, `nge-deploy`, `nge-push` bila memang suara penulis | `nge-` di register resmi |
| Klitik `-nya`, `-lah`, `-pun` | `query-nya`, `loss-nya`, `server-nya` | `querynya`, `lossnya` |
| Akhiran `-kan`, `-i` | Hindari: pakai `di-` saja atau verba Indonesia | `di-deploy-kan`, `di-update-i` |
| Konfiks `pe-an`, `per-an`, `ke-an` | Pakai nomina Inggris: `training`, `deployment`, `availability` | `pe-train-an`, `ke-available-an` |
| Awalan `ber-` | `memiliki latency rendah`, `punya cache` | `ber-latency`, `ber-cache` |

Catatan: `modelnya`, `datanya`, `sistemnya` ditulis serangkai karena sudah kosakata Indonesia. Hubung dipakai untuk kata yang jelas masih Inggris.

## Plural, kapitalisasi, akronim

| Do | Don't |
|---|---|
| "tiga *embedding*", "banyak *query*", "beberapa *baseline*" | "tiga *embeddings*", "banyak *queries*" |
| "LLM" dalam klausa Indonesia | "LLMs" dalam klausa Indonesia |
| Nama artefak sesuai paper: `Triplets`, `Triplets+Text` | Menormalkan nama artefak jadi `triplet` |
| Huruf kecil untuk istilah umum: "*knowledge graph*", "*training set*" | "*Knowledge Graph*", "*Training Set*" di tengah kalimat |
| Kapital asli untuk nama: BM25, PyTorch, GraphRAG, nDCG@10, HotpotQA | `Bm25`, `pytorch`, `ndcg@10` |
| Kembangkan akronim di kemunculan pertama dalam Inggris: "retrieval-augmented generation (RAG)" | Menerjemahkan kepanjangan akronim ke Indonesia |

## Format

| Do | Don't |
|---|---|
| Backtick untuk identifier, path, command, nama field, nilai literal, nama artefak paper. | Backtick di setiap istilah teknis biasa dalam prosa. |
| Miringkan istilah Inggris di dokumen Indonesia. Hanya kata asingnya yang miring, imbuhan dan hubung tegak: `di-*train*`, `*query*-nya`. | Tanda kutip atau bold untuk istilah asing. |
| Tegak untuk: serapan yang sudah umum (data, dataset, model, algoritma, sistem, program, aplikasi, server, file, internet), nama diri dan merek (PyTorch, GitHub), akronim (LLM, API, BM25), identifier dan kode (backtick). | Memiringkan nama diri, merek, akronim, atau kode. |
| Satu istilah, satu perlakuan di seluruh dokumen. Ragu apakah sudah serapan: cek KBBI daring, lalu konsisten. | Menulis `cache` miring di satu paragraf dan tegak di paragraf lain. |
| Tanpa miring: dokumen yang meminta tegak (`docs/thesis-law/`), dokumen Inggris, label UI dan microcopy, slide, naskah lisan, chat, dan post media sosial. | Memaksa miring di dokumen yang aturannya tegak. |
| Desimal titik: `82.6%`. Rentang hubung tanpa spasi: `72-83%`. | Koma desimal, atau rentang dengan "s/d" dan spasi. |
| Satuan dengan spasi: `400 ms`, `2 GB`. Persen rapat: `23.0%`. | `400ms`, `2GB`, `23.0 %`. |
| Ikuti pemisah ribuan yang sudah dipakai dokumen, satu gaya per dokumen. | Mencampur `22.630` dan `22,630` dalam satu dokumen. |

## Code-switching

| Do | Don't |
|---|---|
| Ganti bahasa di batas istilah atau frasa: "pasal yang di-*retrieve* oleh *graph traversal* dua *hop*". | Ganti bahasa di tengah klausa tanpa alasan: "karena *the model overfit* maka hasilnya turun". |
| Pertahankan kolokasi Inggris utuh: `trade-off`, `end-to-end`, `ground truth`, `out-of-distribution`. | Memecah kolokasi: "uji coba ujung ke ujung", "kebenaran dasar". |
| Urutan Indonesia: inti dulu, penjelas sesudahnya: "metode *graph retrieval*", "sistem *hybrid retrieval*". | Urutan Inggris dalam kalimat Indonesia: "*graph retrieval* metode". |
| Partikel dan sapaan santai hanya di register santai: `sih`, `kok`, `deh`, `gw`. | Partikel dan `literally`, `basically`, `which is` di tesis atau review paper. |
| Dokumen berbahasa Inggris: tetap Inggris penuh, istilah hukum Indonesia diberi gloss sekali: `pasal` (article). | Menyelipkan klausa Indonesia di tengah kalimat Inggris. |

## Istilah evaluasi: ground truth, bukan gold

Berlaku di tesis dan tugas kuliah (`AGENTS.MD`, `writing-style`). Dokumen lama diganti saat disentuh.

| Do | Don't |
|---|---|
| `ground truth`, `ground-truth label`, "pasal *ground truth*", "*ground truth* lebih dari satu pasal" | `gold`, `gold label`, `gold target`, `gold standard` |
| Mengganti `gold` jadi `ground truth` pada kalimat yang sedang disunting | Mengganti massal di dokumen yang tidak sedang disunting |
