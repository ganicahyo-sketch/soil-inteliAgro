# Validasi Soil-IntelliSense Agro v1.0.2

## Lulus pada source lokal
- Preflight: 114 pemeriksaan dan 6 XML lulus.
- Isolasi identitas Agro dari Estate: 11 pemeriksaan lulus.
- Katalog komoditas: 16 pemeriksaan lulus.
- Kalkulator jarak/populasi: 4 skenario lulus.
- Uji agronomi: 18 pemeriksaan lulus.
- Arsip laporan dan metadata backup: 13 pemeriksaan lulus.
- Protokol USB Modbus RTU: lulus.
- Kalibrasi sensor: 10 pemeriksaan lulus.
- `PlantingMath.kt` dikompilasi mandiri menggunakan `kotlinc`.

## Batas validasi
- APK Android lengkap belum dibangun atau diuji pada perangkat fisik.
- Gradle Wrapper tidak tersedia di source, Gradle CLI dan Android SDK tidak tersedia di lingkungan pembuatan ini.
- Uji GitHub Actions diperlukan untuk memastikan APK mempunyai package `id.ac.uns.soilintellisense.agro` dan label `Soil-IntelliSense Agro`.
- USB OTG, PDF, backup/restore, serta pemasangan bersamaan dengan Soil-IntelliSense Estate tetap perlu diuji pada perangkat Android nyata.
- Tidak ada commit/push yang dilakukan ke GitHub.
