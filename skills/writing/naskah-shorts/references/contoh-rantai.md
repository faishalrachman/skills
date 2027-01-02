# Contoh rantai: enkripsi

Kamu mau kirim surat cinta ke gebetan di kelas sebelah.
Kamu titip lewat teman sebangku, tapi nyampenya udah dibaca satu kelas.

Berarti tulisannya enggak boleh kebaca orang lain.
Jadi tiap hurufnya kamu geser tiga, A jadi D, B jadi E.
Tapi ketua kelas nyoba geserannya satu-satu. Belum bel masuk, udah kebongkar.
Jadi geserannya kamu bikin beda tiap huruf, ngikutin satu kata rahasia.
Ketua kelasnya nyerah.
Tapi gebetanmu ikut bingung, dia belum tahu kata rahasianya.
Jadi kamu bisikin di kantin. Tapi yang dengar satu meja.
Jadi kamu suruh dia bikin gembok yang banyak.
Gemboknya dibagi ke semua orang, kuncinya dia pegang sendiri.
Kata rahasianya kamu masukin kotak, terus kamu gembok.
Semua orang bisa ngunci, yang bisa buka cuma dia.
Terus ketua kelas nyebar gembok palsu, ditulisin nama gebetanmu.
Jadi kamu cuma pakai gembok yang ada cap guru piketnya. Satu sekolah percaya sama dia.

Selamat, kamu udah bikin enkripsi.
Suratmu nyampe, dan ketua kelas cuma dapat huruf acak-acakan.

Ini juga yang kejadian tiap kamu buka situs yang depannya https.
Dan kalau superkomputer tercepat di dunia disuruh nebak kuncinya satu-satu, butuhnya ribuan triliun tahun.
Gebetanmu keburu nikah.

Mau kita bongkar apa lagi? Tinggal komen aja.

---
Pola: rantai. 192 kata, sekitar 85 detik.

## Referensi

| Kalimat | Klaim | Sumber | Kutipan asli |
|---|---|---|---|
| 4 | Sandi Caesar menggeser tiap huruf tiga langkah | [Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher) | "used it with a shift of three (A becoming D when encrypting, and vice versa when decrypting)" |
| 5-6 | Pilihan gesernya cuma 25, jadi bisa dicoba satu-satu | [Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher) | "Since there are only a limited number of possible shifts (25 in English), an attacker can mount a brute force attack" |
| 7-8 | Sandi Vigenère: geseran tiap huruf ditentukan kata kunci, dan bertahan tiga abad | [Vigenère cipher](https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher) | "each letter of the plaintext is encoded with a different Caesar cipher, whose increment is determined by the corresponding letter of another text, the key"; "it resisted all attempts to break it until 1863, three centuries later" |
| 9-11 | Kunci rahasia harus sampai ke kedua pihak dulu, dan di situ bisa bocor | [Key exchange](https://en.wikipedia.org/wiki/Key_exchange) | "they won't be able to communicate securely without the risk of messages being intercepted and decrypted by a third party who acquired the key during the initial key exchange" |
| 12-13 | Kunci publik boleh disebar, kunci pribadi cuma dipegang pemiliknya | [Key exchange](https://en.wikipedia.org/wiki/Key_exchange) | "The public key can be sent over non-secure channels or shared in public; the private key is only available to its owner." |
| 14 | Kunci publik dipakai buat mengirim kunci rahasia | [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) | "it is common to use a public/private asymmetric key-exchange algorithm to encrypt and exchange a symmetric key" |
| 15, 20 | Siapa saja bisa mengunci, yang bisa membuka cuma pemilik kunci pribadi | [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) | "anyone with a public key can encrypt a message, yielding a ciphertext, but only those who know the corresponding private key can decrypt the ciphertext to obtain the original message" |
| 16 | Kunci publik bisa dipalsukan pihak lain | [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) | "has not been tampered with or replaced by some (perhaps malicious) third party" |
| 17-18 | Sertifikat menyatakan siapa pemilik kunci, penerbitnya dipercaya semua pihak | [Certificate authority](https://en.wikipedia.org/wiki/Certificate_authority) | "A digital certificate certifies the ownership of a public key by the named subject of the certificate."; "A CA acts as a trusted third party" |
| 21 | Situs https memakai susunan yang sama: kunci publik, kunci bersama, sertifikat | [Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security), [HTTPS](https://en.wikipedia.org/wiki/HTTPS) | "The protocols use a handshake with an asymmetric cipher to establish not only cipher settings but also a session-specific shared key with which further communication is encrypted using a symmetric cipher."; "The authentication aspect of HTTPS requires a trusted third party to sign server-side digital certificates." |
| 22 | Kecepatan superkomputer peringkat pertama, per Juni 2026 | [TOP500](https://en.wikipedia.org/wiki/TOP500), [El Capitan](https://en.wikipedia.org/wiki/El_Capitan_(supercomputer)) | "As of June 2026, China's LineShine is the most powerful supercomputer in the TOP500, reaching 2,198 petaFlops on the LINPACK benchmarks."; "It was surpassed as the fastest supercomputer in the world by LineShine." |
| 22 | Cara menghitung lama menebak kunci | [Brute-force attack](https://en.wikipedia.org/wiki/Brute-force_attack) | "a speed of 100 petaFLOPS which could theoretically check 100 trillion ... AES keys per second (assuming 1000 operations per check)" |
| 22 | Hitungan halaman lain: mencoba semua kunci 128 bit butuh lebih dari 10 juta triliun tahun | [Symmetric-key algorithm](https://en.wikipedia.org/wiki/Symmetric-key_algorithm) | "reduce the time required to test all possible iterations from over 10 quintillion years to about six months" |
| 22 | Kunci terpendek AES 128 bit | [Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) | "a key size of 128, 192, or 256 bits" |

Cerita: 1-3, 19, 23-25
Hitungan: kalimat 22 = 2^128 kunci ÷ (2.198 petaFLOPS ÷ 1.000 operasi per kunci) = sekitar 4.900 triliun tahun buat semua kunci. Rata-rata ketemu di separuhnya, jadi tetap ribuan triliun. Halaman kedua menyebut lebih lama lagi, jadi yang dipakai angka yang lebih kecil.
Penyederhanaan: sandi geser dan sandi kata rahasia sekarang gampang dibongkar. Di https tugasnya dipegang AES. Kata rahasianya juga bisa dihitung berdua (Diffie-Hellman), bukan dikirim dalam kotak.

## Yang dicontohkan

- Topik yang tidak bisa dipegang: data jadi surat, kunci publik jadi gembok, sertifikat jadi cap guru piket. Satu konsep satu benda sampai akhir.
- Musuhnya satu orang, ketua kelas, dan dia makin pintar tiap babak. Itu yang melahirkan masalah berikutnya.
- Fakta ekstrem diubah ke benda taruhan: "Gebetanmu keburu nikah."
