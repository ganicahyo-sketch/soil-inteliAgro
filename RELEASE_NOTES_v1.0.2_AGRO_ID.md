# Soil-IntelliSense Agro v1.0.2

Rilis awal aplikasi Agro sebagai produk Android terpisah dari Soil-IntelliSense Estate. Basis fitur dan model agronomi berasal dari source keluarga Soil-IntelliSense v1.6.2, tetapi identitas instalasi, database, backup, dan konfigurasi build Agro berdiri sendiri.

## Identitas Android
- Nama aplikasi: Soil-IntelliSense Agro
- Application ID: `id.ac.uns.soilintellisense.agro`
- Kotlin/Android namespace: `id.ac.uns.soilintellisense`
- VersionName: `1.0.2`
- VersionCode: `1`
- Database: `soil_intellisense_agro.db`
- SQLite schema: `7`
- Reference seed: `4`

## Katalog dan kalkulator
- Kelompok: pangan, serealia, umbi-umbian, sayuran, tanaman buah semusim, dan tanaman buah tahunan.
- Termasuk cabai rawit, sayuran daun, sayuran buah, buah tropis, buah subtropis, dan beberapa komoditas perkebunan pada baseline.
- Kalkulator: jarak antarbaris, jarak dalam baris, pola persegi/persegi panjang atau segitiga, luas efektif, tingkat tanaman hidup, cadangan benih/bibit, titik tanam dan populasi.
- Untuk komoditas tanpa SOP pemupukan spesifik yang tervalidasi, aplikasi tidak mengarang dosis otomatis.

## Isolasi dari Estate
- Estate tetap memakai `id.ac.uns.soilintellisense`.
- Agro memakai `id.ac.uns.soilintellisense.agro`.
- Database, SharedPreferences UI, aksi USB permission/reminder, authority FileProvider, dan format backup Agro dipisahkan.
- File backup Agro memakai marker `soil-intellisense-agro-backup` dan hanya diterima oleh aplikasi Agro.
- Kedua APK dapat dipasang berdampingan. Jangan unggah source Agro ke repository Estate; gunakan repository GitHub tersendiri.

## Validasi
Source statis dan pengujian offline dijalankan ulang setelah perubahan identitas. APK tetap perlu dibangun melalui GitHub Actions dan diuji pada perangkat Android.


## Perubahan EC v1.0.2 — ambang penguat koreksi pupuk

- Ambang minimum EC sensor untuk memperkuat koreksi N/P/K ditetapkan **2.000 µS/cm (2,0 dS/m)**. Pada nilai tepat 2.000, faktor EC = 1; penguatan hanya aktif jika nilai EC sensor lebih besar dari 2.000.
- Klasifikasi EC lima tingkat tetap terpisah dan tidak diubah.
- N/P/K yang masih rendah tetap mendapat dosis SOP penuh; EC tidak boleh memotong unsur yang belum memenuhi syarat koreksi.
- Faktor akhir menggunakan nilai terkecil, bukan perkalian; batas pengurangan tetap 30%.
- Jika database lama masih menyimpan ambang EC sebelumnya, aplikasi akan memperbarui hanya parameter EC tanpa menghapus data lahan, pengukuran, atau kalibrasi.
