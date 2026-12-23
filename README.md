## Perubahan Agro 1.0.3 — Kelas kesesuaian komoditas dari delapan parameter sensor

Lihat `RELEASE_NOTES_v1.0.3_AGRO_ID.md` dan `docs/CROP_SUITABILITY_EIGHT_SENSOR_PARAMETERS_ID.md`. Fitur ini ditambahkan ke Analisis, Detail, dan PDF tanpa mengganti rekomendasi SOP.

# Soil-IntelliSense Agro v1.0.3 — Android Native

Aplikasi Android terpisah untuk pemantauan kondisi tanah, interpretasi kesuburan, rekomendasi pemupukan, dan perhitungan populasi tanaman pangan serta hortikultura.

## Identitas produk Agro
- Nama aplikasi Android: **Soil-IntelliSense Agro**
- Application ID: `id.ac.uns.soilintellisense.agro`
- Kotlin/Android namespace: `id.ac.uns.soilintellisense` (dipertahankan agar source native kompatibel tanpa pemindahan package yang tidak diperlukan)
- VersionName: `1.0.3`
- VersionCode: `1`
- Database lokal: `soil_intellisense_agro.db`
- Format backup: `soil-intellisense-agro-backup` (terpisah dari Estate)
- SQLite schema: v7; reference seed v4

**Pemisahan dari Estate:** Soil-IntelliSense Estate tetap menggunakan Application ID lama `id.ac.uns.soilintellisense`. Agro memakai Application ID berbeda, database privat terpisah, identitas backup tersendiri, serta nama SharedPreferences khusus Agro. Keduanya dapat dipasang bersamaan di satu perangkat Android. Jangan menerapkan paket Agro ke repository/branch `main` milik Estate; buat repository GitHub baru untuk Agro.

## Komoditas
Katalog mencakup tanaman perkebunan yang sudah berada pada baseline, kelompok pangan, serealia, umbi, sayuran, cabai rawit, buah semusim, dan buah tahunan. Untuk rincian komoditas serta acuan jarak tanam, lihat `RELEASE_NOTES_v1.0.2_AGRO_ID.md` dan `docs/PLANTING_SPACING_AND_POPULATION_ID.md`.

## Fitur yang dipertahankan
- USB OTG Soil Meter 8-in-1 melalui CH34x serial dan Modbus RTU, diagnostik TX/RX dan CRC.
- Input manual, kalibrasi, validasi pH 0–14, dan riwayat lokal.
- Profil beberapa lahan, grafik delapan parameter, perbandingan antar-lahan.
- Analisis hara, rekomendasi pupuk tunggal, simulasi substitusi NPK majemuk, dan laporan PDF profesional.
- Arsip laporan PDF yang dapat ditinjau dan dihapus, backup/restore dengan validasi SHA-256, pengingat, dan ekspor CSV.
- Katalog jarak tanam dan kalkulator populasi: pola persegi/persegi panjang atau segitiga, luas efektif, tanaman hidup, serta cadangan benih/bibit.

## Cara membuat repository GitHub Agro
1. Buat **repository GitHub baru** khusus Agro, misalnya `Soil-IntelliSense-Agro`; jangan gunakan repository Estate.
2. Ekstrak ZIP Full Source v1.0.3 lalu unggah seluruh isi folder ke root repository baru tersebut.
3. Commit dan push ke branch `main` repository Agro.
4. Buka tab **Actions** dan jalankan workflow **Build Soil-IntelliSense Agro Android v1.0.3**.
5. Jika workflow berhasil, unduh artifact `Soil-IntelliSense-Agro-Android-v1.0.3`.

GitHub Overlay tersedia untuk repository Agro yang sudah memiliki struktur baseline native v1.6.2. Jangan menimpa repository Estate dengan overlay ini.

## Pengujian source lokal
```bash
python3 tools/preflight.py
python3 tools/test_agro_identity.py
python3 tools/test_crop_groups.py
python3 tools/test_planting_math.py
python3 tools/test_agronomy.py
python3 tools/test_report_archive.py
bash tools/test_soil_meter_protocol.sh
bash tools/test_sensor_calibration_math.sh
```

## Batas validasi
Paket ini merupakan source Android native. APK belum dikompilasi atau diuji pada perangkat fisik dalam sesi pembuatan ini. Jalankan workflow GitHub Actions pada repository Agro dan lakukan uji Android nyata, termasuk USB OTG, PDF, serta backup/restore.

## Perubahan Agro 1.0.2 — koreksi dosis sensor N/P/K dan EC

N/P/K berstatus rendah tidak dikurangi. Faktor tiap unsur aktif setelah melewati ambang rendah (N 126; P 6,6; K 78,2 mg/kg). EC sensor dinormalisasi ke µS/cm, ambang 2.000; EC hanya memperkuat koreksi pada unsur yang sudah melewati ambang rendah, bukan mengurangi unsur yang masih rendah. Faktor akhir menggunakan nilai terkecil, bukan perkalian; batas pengurangan maksimum 30%. EC laboratorium tidak digunakan sebagai pengganti pembacaan sensor.
