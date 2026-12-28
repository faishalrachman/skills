# Sumber

Dibaca pada 2026-12-17 (shallow clone). Tidak ada teks yang disalin: aturan di skill ini ditulis ulang dan disesuaikan dengan `Writing Style.md` dan `AGENTS.MD`. Lisensi dicatat karena menentukan apa yang boleh diadaptasi.

| Repo | Lisensi | Dipakai | Dibuang atau dibalik |
|---|---|---|---|
| `adenaufal/anti-slop-writing` | MIT | Pola khas Indonesia (BI-1 sampai BI-12): pembuka temporal, `dapat dilihat bahwa`, `di mana`, nominalisasi, pasangan `tantangan dan peluang`. Tier register. Aturan anti-translationese. | Saran menambah "ketidaksempurnaan manusiawi". Saran memakai code-switching Inggris santai (`literally`, `which is`) sebagai penanda natural. |
| `alvinindra/bahasa-skills` | MIT | Sepuluh pola L1-L10, "jangan menukar slop dengan slop", kejujuran sitasi (`bahasa-peneliti`), pemeriksa lokal `periksa.py` sebagai model untuk `cek.py`, sikap terhadap detektor AI. | Tabel padanan istilah asing dan aturan huruf miring. Dibalik hanya padanannya: istilah CS tidak diterjemahkan. Aturan huruf miring dipertahankan. |
| `blader/humanizer` | MIT | Struktur "protect dulu": kutipan, angka, klaim, kekuatan kesimpulan. Pola staging (not X but Y, closer satu baris, run-up), triad paksa, bold dekoratif, chatbot residue. Prinsip "tulisan yang sudah bekerja jangan disentuh". | Saran menambah fakta yang "diketahui benar" meski tidak ada di sumber. |
| `labarba/sciwrite` | CC-BY-4.0 | Gotchas: jangan ubah kekuatan klaim, jangan sentuh math dan sitasi, jangan edit kutipan, pertahankan ejaan penulis. Mode review vs edit. | Audit enam tahap penuh (terlalu luas untuk skill gaya). |
| `hanlulong/econ-writing-skill` | MIT | Prinsip klaim konkret dengan besaran, abstrak pendek dan konkret, tanpa throat-clearing. | Aturan spesifik paper ekonomi (LaTeX, tabel regresi). |
| `ShZhao27208/Aut_Sci_Write` (`sci-polish`) | AGPL-3.0 | Hanya gagasan umum: daftar kata Tier 1 dibuang, struktur Phase A dan B. Tidak ada teks yang disalin karena lisensi AGPL. | Seluruh strategi burstiness dan perplexity untuk menurunkan skor detektor. Bertentangan dengan tujuan skill ini dan dengan batas kalimat di `Writing Style.md`. |
| `Master-cai/Research-Paper-Writing-Skills` | MIT | Satu paragraf satu pesan, reverse outlining, cek klaim di abstrak terhadap bukti eksperimen. | Panduan figur dan layout. |
| `andrehuang/academic-writing-agents` | MIT | Gagasan orkestrasi banyak agent untuk review. | Tidak dipakai: skill ini sengaja satu agent dan ringan. |
| `WenyuChiou/ai-research-skills` | MIT | Tidak ada. Katalog alur riset (literatur, memori proyek), bukan gaya penulisan. | Semua. |
| `WantongC/journal-adapt-writing-skill` | MIT | Gagasan membangun style profile dari korpus. Kandidat untuk skill terpisah bila perlu menyesuaikan dengan jurnal sasaran. | Belum dipakai. |
| `lishix520/academic-paper-skills` | MIT | Tidak ada. Perencanaan paper filsafat dan humaniora. | Semua. |
| `InternScience/Awesome-Scientific-Skills` | MIT | Tidak ada. Kurasi skill ilmiah (PubMed, rdkit), bukan penulisan. | Semua. |

## Asal persona

| Persona | Asal |
|---|---|
| Peneliti | Adaptasi `bahasa-peneliti` (+ `kalimat-akademik.md`, `struktur-sitasi.md`). Diubah: istilah asing tetap miring tetapi tanpa padanan Indonesia, desimal titik. |
| Mahasiswa | Turunan persona peneliti. Struktur makalah dan batas klaim ditulis sendiri berdasarkan praktik umum makalah kuliah. Perlu dicocokkan dengan template dosen. |
| Speaker | Tidak ada di `bahasa-skills` (pencarian webinar, pidato, public speaking, personal brand kosong). Ditulis sendiri dari prinsip `bahasa-marketing` (spesifik, jujur, uji baca nyaring). Perlakukan sebagai draf. |
| Website | Adaptasi `bahasa-website` dan `bahasa-marketing` (+ `copywriting.md`, `halaman-situs.md`). Diubah: pilihan istilah antarmuka menurut audiens, bukan default Indonesia. Aturan EPI dan larangan jembatan robotik dipertahankan. |

## Catatan

- Eksperimen di `alvinindra/bahasa-skills/penelitian/laporan.md` tidak menemukan perbedaan bermakna antara naskah dengan dan tanpa skill (H1, H2, H3 tidak terkonfirmasi, persetujuan antarjuri rendah). Jadi `scripts/cek.py` dan skill ini juga tidak boleh diklaim terbukti meningkatkan mutu. Nilainya ada di konsistensi aturan, bukan di klaim efek.
- Lima repo terakhir di tabel (agents, katalog, journal-adapt, paper-skills, awesome) hampir tidak berkaitan dengan humanizer. Kalau perlu skill perencanaan paper atau adaptasi jurnal, itu tugas terpisah.
