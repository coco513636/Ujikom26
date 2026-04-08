Parkiran

 Web untuk mengelola parkir yang dibuat menggunakan flask dan MySQL, serta sudah terintegrasi dengan pembayaran Midtrans versi sandbox. Sistem ini mendukung beberapa jenis pengguna seperti Admin, Petugas, dan Owner, serta bisa mencatat transaksi kendaraan masuk dan keluar secara real-time.

---------------------------------------------------------------------------------------------

Fitur Utama

Manajemen Pengguna
Mengelola data user (tambah, edit, hapus) dengan role Admin, Petugas, dan Owner

Manajemen Area Parkir
Mengatur area parkir, termasuk kapasitas dan jumlah slot yang terisi

Manajemen Kendaraan
Menyimpan data kendaraan seperti plat nomor, jenis, warna, dan pemilik

Manajemen Tarif
Mengatur tarif parkir per jam sesuai jenis kendaraan (motor, mobil, dll)

Transaksi Parkir
Mencatat kendaraan masuk dan keluar, termasuk perhitungan durasi dan biaya secara otomatis

Pembayaran
Bisa dilakukan secara tunai atau non-tunai melalui Midtrans (QRIS, GoPay)

Cetak Struk
Struk bisa langsung dicetak setelah pembayaran selesai

Rekap Transaksi
Menampilkan laporan pendapatan berdasarkan rentang tanggal (khusus Owner)

Log Aktivitas
Menyimpan riwayat aktivitas semua pengguna di sistem

----------------------------------------------------------------------------------------------

Alat dan bahan yang Digunakan

Backend: Python (Flask)
Database: MySQL
Payment Gateway: Midtrans (Snap)
Frontend: HTML, CSS, JS
Koneksi database: mysql connector python

----------------------------------------------------------------------------------------------

Jalankan aplikasi:

python app.py

Web bisa diakses di:
127.0.0.1:5000

----------------------------------------------------------------------------------------------

Akun dummy

Admin
Username: admin
Password: admin123

Petugas
Username: petugas
Password: petugas123

Owner
Username: owner
Password: owner123

------------------------------------------------------------------------------------

Hak Akses Pengguna


Admin

Mengelola user
Mengelola area parkir
Mengatur tarif
Mengelola data kendaraan
Melihat log aktivitas

------------------------------------------------------------------------------------

Petugas

Mengelola transaksi parkir (masuk & keluar)

------------------------------------------------------------------------------------

Owner

Melihat rekap transaksi

------------------------------------------------------------------------------------

Alur Transaksi

Kendaraan masuk:

Petugas menginput data kendaraan (plat, jenis, warna, nama pemilik)
Sistem mencatat waktu masuk dan menentukan tarif otomatis

Kendaraan keluar:

Jika bayar tunai, struk langsung dicetak
Jika non-tunai, diarahkan ke halaman Midtrans, sistem cek status pembayaran, lalu cetak struk

-----------------------------------------------------------------------------------------------

Database

Tabel yang digunakan:

tb_user = data pengguna dan role
tb_area_parkir = data area parkir
tb_kendaraan = data kendaraan
tb_tarif = tarif parkir
tb_transaksi = data transaksi parkir
tb_log_aktivitas = riwayat aktivitas pengguna

-----------------------------------------------------------------------------------------------

