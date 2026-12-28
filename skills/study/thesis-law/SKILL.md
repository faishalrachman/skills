---
name: thesis-law
description: Konteks tesis S2 Socioinformatics LAW (Ontology-Guided Graph Retrieval untuk pasal dari putusan pidana Indonesia). Pakai saat menyunting, menganalisis, atau menulis apa pun di docs/thesis-law, atau saat ditanya soal keputusan desain, hipotesis, angka, atau scope tesis.
---

# Tesis LAW: konteks kerja

Sumber kebenaran: `docs/thesis-law/Living Document — Log Keputusan & Temuan.md`. Kalau dokumen lain bertentangan, Living Document yang menang.

## Wajib baca urutan ini
1. `docs/thesis-law/Living Document — Log Keputusan & Temuan.md`
2. `docs/thesis-law/Writing Style.md` (lihat skill `writing-style`)
3. Dokumen topik yang disunting

## Aturan tiap update (dari AGENTS.MD)
- Perubahan scope masuk log: entri `K-NN` baru di **paling atas** bagian Log keputusan. Format: Keputusan, Alasan, Konsekuensi, Yang dibuang. Jangan ubah entri lama; kalau salah, buat entri baru yang menyebut nomornya.
- Angka baru wajib punya cara hitung: nama skrip di `Thesis/Code/`, atau tulis "hitung manual" beserta korpus, filter, dan tanggal.
- Dokumen yang tergugurkan diberi blok kutipan `> **CATATAN YYYY-MM-DD.** ...` di awal. Jangan dihapus.
- Tabel `Status per YYYY-MM-DD` di Living Document diperbarui setelah tiap update.

## Batas yang tidak boleh dilanggar (dikunci)
| Larangan | Keputusan |
|---|---|
| Menambah edge graf dari teks putusan | K-03 |
| Memakai `pertimbangan_hukum` sebagai query | K-01 |
| Memakai `riwayat_dakwaan` sebagai query | K-01 |
| Ayat sebagai unit retrieval | K-07 |
| Status keberlakuan sebagai label statis | K-09 |
| Hipotesis baru sebelum H1-H3 diuji | K-04 |
| Menyebut penilaian pakar, SME, atau anotasi manual | K-08 |

## Scope saat ini
- Legal provision retrieval dari putusan pidana tingkat pertama Indo-Law.
- Query = bagian fakta. Gold = sitasi pasal di pertimbangan hukum.
- Graf hanya dari teks peraturan. Unit = pasal.
- Hipotesis: H1 (provision-level), H2 (path-level, diarahkan ulang), H3 (kontribusi relasi). `jo.` = irisan validasi, bukan hipotesis.
- Validasi: empat uji mekanis, tanpa pakar.
- Blocker: teks lima statuta inti belum ada (KUHP lama, UU Narkotika, KUHAP, UU Tipikor, KUHP baru).

## Verifikasi sebelum selesai
1. Ada entri log baru kalau scope berubah.
2. Setiap angka baru punya sumber skrip.
3. Dokumen yang tergugurkan sudah diberi catatan.
4. Tabel status diperbarui.
5. Tidak ada larangan di tabel batas yang dilanggar.

Catatan: `docs/thesis-law/README.MD` dan `AGENTS.MD` adalah rujukan asli. Skill ini ringkasannya.
