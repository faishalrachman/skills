---
name: tugas-kuliah
description: Template dan alur untuk membuat makalah dan slide tugas kuliah atau sidang proposal dalam LaTeX (Indonesia atau Inggris), dengan alur cerita lima babak, trace sumber (kutipan teks asli dan halaman PDF), dan ceklis Do/Don't anti-slop yang bisa dijalankan. Pakai saat diminta membuat makalah, slide, presentasi, atau tugas kuliah baru, menerjemahkan slide ke Inggris, atau mengaudit makalah dan slide yang sudah ada.
---

# Tugas kuliah: makalah dan slide

Diturunkan dari proposal tesis di `docs/thesis-law/proposal/` (dibuat dan diaudit 2026-12-17 sampai 18). Skill ini menyimpan polanya supaya tugas berikutnya tidak mengulang dari nol.

Urutan prioritas aturan: permintaan user, lalu `docs/thesis-law/Writing Style.md` dan `AGENTS.MD` bila tugasnya di `docs/thesis-law/`, lalu skill `writing-style` dan `humanizer-cs`, lalu skill ini. Untuk tugas yang menyentuh tesis LAW, baca juga skill `thesis-law` dan Living Document.

## Isi skill

| Berkas | Fungsi |
|---|---|
| `template/makalah/` | `makalah.tex` (article, A4, 11pt Times, spasi 1.5, kiri 4 cm), `tugas.sty`, `pustaka.bib`, `TRACE.md` |
| `template/slides/slides.tex` | Beamer 16:9 dengan makro `\asli`, `\angka`, `\babak`, `\isi`, dan gaya diagram TikZ |
| `scripts/baru.py` | Menyalin template ke folder tugas dan mengisi judul, nama, NIM, mata kuliah, bahasa |
| `scripts/cek-tugas.py` | Memeriksa sebagian ceklis secara mesin, opsi `--build` untuk kompilasi |
| `references/checklist.md` | Seluruh Do/Don't sebagai ceklis, dengan penanda mana yang dicek mesin |
| `references/alur-cerita.md` | Lima babak: Tokoh, Premis, Konflik, Rancangan, Yang belum selesai |

## Alur kerja

1. **Tanya satu hal bila belum jelas**: jenis (tugas, proposal, sidang), bahasa (`id` atau `en`), dan folder tujuan. Selain itu pakai default.
2. **Scaffold**:
   ```bash
   python3 .claude/skills/tugas-kuliah/scripts/baru.py docs/<folder-tugas> \
     --judul "Judul" --nama "Nama" --nim "NIM" --matkul "Mata kuliah" --bahasa id --jenis tugas
   ```
   Hasilnya `makalah/` dan `slides/` di folder itu. Gunakan `--hanya makalah` atau `--hanya slides` bila hanya salah satu.
3. **Kumpulkan sumber dulu, tulis kemudian.** Untuk tiap paper yang akan dikutip: `pdftotext -layout file.pdf -`, cari kalimat yang mendukung klaim, catat di `makalah/TRACE.md` (klaim, file, halaman PDF, teks asli). Paper tanpa PDF di repo tidak dipakai untuk klaim berangka. Entri `.bib` hanya dari sumber yang sudah dibaca.
4. **Isi makalah** mengikuti komentar di `makalah.tex`. Tulis dengan persona peneliti (`humanizer-cs/references/persona-peneliti.md`). Hapus entri contoh di `pustaka.bib`.
5. **Isi slide** dengan alur lima babak (`references/alur-cerita.md`). Persona speaker (`persona-speaker.md`): satu ide per slide, judul berupa pernyataan, angka presisi di slide, penutup satu langkah konkret. Setiap slide bersitasi memakai `\asli{teks asli}{sumber, hlm. PDF n}`. Bila user meminta gaya Docuvlog untuk presentasinya, naskah ucapan mengikuti skill `essay-style` (`references/presentasi.md`, `audiens=kelas` atau `formal`), sedangkan urutan lima babak, teks slide, dan trace sumber tetap dari skill ini.
6. **Cek**:
   ```bash
   python3 .claude/skills/tugas-kuliah/scripts/cek-tugas.py docs/<folder-tugas> --build
   ```
   Perbaiki semua temuan kecuali yang jelas positif palsu (sintaks TikZ yang terbaca sebagai em dash). Lalu baca sendiri terhadap `references/checklist.md`, karena mesin hanya menangkap sebagian.
7. **Cek visual**: render `pdftoppm -r 50 -png slides.pdf pg` dan susun dengan `montage pg-*.png -tile 5x5 -geometry +3+3 m.png`. Cari teks terpotong, slide terlalu padat, dan label bertabrakan.
8. **Versi Inggris**: salin `slides.tex` ke `slides_en.tex`, ganti opsi babel ke `english`, label babak, dan teks. Kutipan sumber tidak diubah. Istilah hukum atau istilah lokal diberi gloss sekali. Jalankan cek yang sama. Hindari kata `leverage`, `robust`, `novel`, `crucial`, `comprehensive`, `seamless`, `delve`, `moreover`.
9. Simpan PDF hasil, dan kirim ke user bila diminta.

## Aturan yang tidak boleh dilanggar

- Jangan menulis rujukan dari ingatan. Tandai `[RUJUKAN DIPERLUKAN: klaim]` bila sumber belum ada.
- Jangan menambah fakta, angka, nama, atau sitasi yang tidak ada di sumber. Jangan mengarang tokoh atau kutipan untuk cerita.
- Jangan memakai Mini Proposal, catatan review, atau ringkasan lama sebagai sumber akhir. Angkanya dicek ulang ke naskah.
- `\isi{...}` harus habis sebelum dikumpulkan. `cek-tugas.py` menghitung sisanya.
- Istilah evaluasi: `ground truth`, bukan `gold`.
- Kredensial narasumber yang berbeda antar-dokumen hanya dipakai bila konsisten. Tanggal wawancara dicatat atau ditulis belum tercatat.

## Catatan teknis

- Toolchain: `latexmk`, TeX Live dengan `mathptmx`, `helvet`, `txtt`, `natbib`, `beamer`. Tanpa `lmodern` dan `newtx`.
- `\en{}` miring di makalah berbahasa Indonesia dan tegak di makalah berbahasa Inggris dan di slide. Satu perlakuan per dokumen.
- Slide memakai `../makalah/pustaka.bib`, jadi `makalah/` dan `slides/` harus bersaudara.
- Margin kiri 4 cm dan spasi 1.5 mengikuti Thesis Guideline Telkom. Ubah di `tugas.sty` bila dosen meminta format lain.
- `cek.py` milik `humanizer-cs` dibuat untuk Markdown. Pada `.tex` sintaks TikZ (`!`, `--`) menghasilkan positif palsu; `cek-tugas.py` sudah menyaringnya.
