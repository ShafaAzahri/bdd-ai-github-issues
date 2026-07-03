# Tabel Analisis Praktikum BDD & GitHub Actions Automation

| No. | Aktivitas Praktikum | Kendala/Observasi | Solusi/Perbaikan |
|---|---|---|---|
| **1.** | Menyusun skenario BDD dengan menggunakan AI | AI menghasilkan skenario BDD (Given-When-Then) yang sangat terstruktur untuk kasus positif dan negatif berdasarkan user story. | Melakukan review manual untuk menjamin ketepatan skenario dan kesesuaian format dengan cerita pengguna. |
| **2.** | Dokumentasi test case ke issues | Saat mencoba menambahkan issue berlabel menggunakan `gh` CLI ke repositori yang baru dibuat, terjadi error karena label `bdd` dan `test-case` belum didefinisikan. | Membuat label `bdd` dan `test-case` terlebih dahulu menggunakan perintah `gh label create` sebelum membuat issue. |
| **3.** | Mengimplementasikan skrip logika | Skrip `promo_test.py` dapat memverifikasi logika diskon menggunakan serangkaian `assert` untuk skenario positif dan negatif. | Menambahkan output visual (`print`) untuk menandakan semua assertion berhasil dilewati. |
| **4.** | Setup GitHub Actions | Terdapat warning deprecation Node.js 20 pada workflow runner GitHub Actions. | Menggunakan action versi terbaru (seperti `actions/checkout@v4` dan `actions/setup-python@v5`) untuk menjaga kompatibilitas masa depan. |
| **5.** | Automasi & Validasi hasil | Terjadi kendala deteksi otentikasi `gh` CLI karena variabel lingkungan `GITHUB_TOKEN` global bernilai tidak valid. | Menghapus sementara nilai token (`$env:GITHUB_TOKEN=""` pada PowerShell) agar CLI beralih menggunakan keyring bawaan sistem. |
