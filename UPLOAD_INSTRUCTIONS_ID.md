# Instruksi GitHub — Soil-IntelliSense Agro v1.0.2

1. Buat repository GitHub **baru** khusus Agro, misalnya `Soil-IntelliSense-Agro`. Jangan gunakan repository Estate.
2. Gunakan ZIP Full Source Agro v1.0.2 sebagai isi awal repository baru, lalu commit dan push ke branch `main`.
3. Jika repository Agro sudah berisi baseline native v1.6.2 yang berdiri sendiri, ekstrak ZIP GitHub Overlay Agro v1.0.2 ke root repository Agro tersebut.
4. Jalankan workflow `Build Soil-IntelliSense Agro Android v1.0.2` melalui GitHub Actions.
5. Unduh artifact `Soil-IntelliSense-Agro-Android-v1.0.2` setelah workflow berhasil.
6. Instal APK dan uji USB OTG, pemilihan komoditas, kalkulator populasi, arsip PDF, serta backup/restore.

**Penting:** jangan merge atau push paket Agro ke repository/branch utama Soil-IntelliSense Estate. Application ID Agro memang terpisah agar dua APK dapat terpasang bersamaan; source build juga perlu dikelola dalam repository terpisah.
