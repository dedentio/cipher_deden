🧩 Panduan Penggunaan Aplikasi Caesar & Vigenère Cipher
Aplikasi ini berfungsi untuk melakukan enkripsi (mengubah teks asli menjadi sandi) dan dekripsi (mengembalikan sandi menjadi teks asli) menggunakan dua metode klasik:
Caesar Cipher

Vigenère Cipher
⚙️ 1. Jalankan Program
Pastikan Python sudah terpasang.
Klik dua kali file caesar_vigenere_gui.py atau jalankan lewat VS Code dengan menekan tombol ▶️ Run.
Maka akan muncul jendela aplikasi berjudul:
“Caesar & Vigenère Cipher (File)”

📁 2. Siapkan File Teks
Buat dua file teks di komputer kamu:
File input (.txt): berisi teks yang ingin dienkripsi atau didekripsi.
Contoh:
HELLO WORLD

Simpan dengan nama plaintext.txt
File output (.txt): nanti akan berisi hasil enkripsi atau dekripsi.
Misalnya, buat file kosong bernama cipher.txt

🔐 3. Enkripsi (Mengubah Teks Jadi Sandi)
Pada bagian Metode Cipher, pilih:
“Caesar” untuk metode pergeseran huruf.
“Vigenère” untuk metode berbasis kata kunci.
Pada bagian Mode, pilih:
“Encrypt”
Klik Browse pada File Input (.txt) dan pilih file teks yang berisi pesan asli (contoh: plaintext.txt).
Klik Browse pada File Output (.txt) dan pilih lokasi penyimpanan hasil (contoh: cipher.txt).

Isi bagian Shift / Key:
Jika metode Caesar, isi dengan angka, misalnya 3
Jika metode Vigenère, isi dengan kata kunci, misalnya LEMON
Klik tombol Proses
👉 Maka hasil enkripsi akan muncul di kotak bawah (“Hasil”) dan otomatis tersimpan di file output.

🔓 4. Dekripsi (Mengembalikan Teks Asli)
Pilih Metode Cipher sesuai dengan yang digunakan saat enkripsi.
Misalnya, kalau sebelumnya pakai Vigenère, maka pilih “Vigenère”.
Pilih Mode: Decrypt

Pilih File Input (.txt) yang berisi teks terenkripsi (hasil dari langkah sebelumnya).

Tentukan File Output (.txt) tempat menyimpan hasil dekripsi.

Masukkan Shift / Key yang sama dengan saat enkripsi.
(Kalau Caesar: angka yang sama. Kalau Vigenère: kata kunci yang sama.)

Klik Proses
👉 Maka hasil dekripsi akan tampil di kolom bawah dan juga tersimpan di file output.

💾 5. Cek File Output
Buka file output .txt yang kamu tentukan.
Jika enkripsi, file itu berisi teks sandi (ciphertext)
Jika dekripsi, file itu berisi teks asli (plaintext)

📚 Contoh Penggunaan
🔸 Caesar Cipher
Input file: berisi HELLO WORLD
Shift: 3
Mode: Encrypt
Output: KHOOR ZRUOG

🔸 Vigenère Cipher
Input file: berisi ATTACK AT DAWN
Key: LEMON
Mode: Encrypt
Output: LXFOPV EF RNHR

⚠️ Catatan
Caesar Cipher hanya menerima angka pada kolom Shift / Key
Vigenère Cipher hanya menerima huruf (tanpa spasi atau angka)
File input harus .txt, bukan Word atau PDF
Jika file tidak terbaca, pastikan tidak sedang dibuka di program lain
