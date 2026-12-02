# XBOX G88 EDITION — Tahap 2: Integrasi Core Emulator Xbox Original

## Status yang sebenarnya

Paket ini adalah **kit integrasi/build**, bukan APK yang sudah berhasil dibuat dan bukan klaim bahwa semua game stabil 30 FPS. Kit ini mengambil source emulator Android yang benar-benar berisi core native xemu, menerapkan branding XBOX G88 EDITION dan default renderer Vulkan, lalu mencoba build APK lewat GitHub Actions.

Core basis: [Ashnar2602/X-OG_Mobile](https://github.com/Ashnar2602/X-OG_Mobile), commit `dc9ee229430a2a9d5f0735817254929fbfedc473`. Proyek upstream menjelaskan dirinya masih experimental/proof-of-concept. Ia memiliki core native xemu yang dibundel sebagai library ARM64, Vulkan presenter, input/audio, pemindai game, dan penghitung FPS.

**Jangan menyebut build berhasil sampai workflow selesai hijau dan APK sudah diuji pada HP nyata.** Build belum dijalankan dari paket ini.

## Target perangkat

- Android 10+ (API 29+).
- CPU/ABI 64-bit ARM (`arm64-v8a`).
- RAM 4 GB sebagai target minimum eksperimen; RAM 8 GB atau lebih lebih disarankan untuk core Xbox Original.
- GPU dengan driver Vulkan yang berfungsi. Helio G80/G88 memakai GPU Mali, bukan Adreno.
- Penyimpanan kosong yang cukup untuk APK, file sistem hasil dump legal, dan game. Sediakan ruang ekstra untuk cache dan log.

## Kenapa Tahap 2 memakai Vulkan saja

Pada source upstream yang dipin, pilihan `OpenGL-GLES` disebut sebagai presenter/fallback yang masih eksperimental/stub, sedangkan jalur renderer utama adalah Vulkan. Karena itu patch menyembunyikan pilihan OpenGL yang belum dapat dijanjikan berfungsi. Ini lebih jujur daripada menampilkan pilihan renderer yang bisa menghasilkan layar hitam. Jalur GLES dapat ditambahkan lagi setelah diimplementasikan dan diuji secara khusus pada Mali.

## Performa dan istilah “overclock”

Aplikasi Android biasa tidak dapat menaikkan clock CPU/GPU secara aman hanya lewat Java. Overclock biasanya memerlukan dukungan kernel/driver khusus dan akses root, dan tidak menjamin performa lebih tinggi; panas dapat membuat perangkat melakukan thermal throttling.

Tahap ini menggunakan Vulkan sebagai renderer utama dan memanfaatkan penghitung FPS yang sudah ada dalam core. **30 FPS adalah sasaran pengujian per game, bukan janji universal.** Banyak game Xbox Original berat untuk emulasi x86 dan lapisan grafisnya, sementara basis upstream masih eksperimental serta memiliki laporan masalah pause/resume pada sebagian perangkat.

## Cara menghasilkan APK lewat HP

1. Unduh dan ekstrak ZIP ini.
2. Buat repositori baru di GitHub, misalnya `XBOX-G88-EDITION-STAGE2`.
3. Unggah seluruh isi folder ini ke root repositori (termasuk folder `.github`).
4. Buka tab **Actions**. Pilih workflow **Build XBOX G88 Edition (Stage 2)**, lalu tekan **Run workflow**.
5. Tunggu workflow selesai. Jika gagal, buka job yang merah dan ambil log error; jangan menganggap APK ada bila job gagal.
6. Jika berhasil, unduh artefak `XBOX-G88-EDITION-stage2-apk` dan `XBOX-G88-EDITION-stage2-source`.
7. APK debug dapat diuji pada Android 10+ ARM64 yang memiliki Vulkan. Artefak source ZIP berisi source upstream yang telah dipatch dan dibutuhkan untuk inspeksi/perbaikan lanjutan.

Workflow mengunduh source upstream ketika build berjalan, jadi ZIP kecil ini **bukan proyek Gradle mandiri yang langsung bisa dibuka di JStudio**. Untuk edit penuh di IDE setelah build, unduh artefak source ZIP dari Actions. SDK/NDK dan library native disiapkan oleh workflow cloud.

## File Xbox yang harus disiapkan sendiri

Core ini tidak memasukkan BIOS, MCPX ROM, HDD image, dashboard, atau game Microsoft berhak cipta. Import hanya file yang kamu peroleh secara legal dari perangkat/media milikmu. Jangan mengunduh paket BIOS/game bajakan dari tautan acak.

## Batasan yang belum selesai

- Tidak ada jaminan seluruh game kompatibel.
- Tidak ada jaminan 30 FPS pada Helio G80/G88 atau RAM 4 GB.
- OpenGL ES sebagai renderer emulasi belum diaktifkan pada patch ini; Vulkan adalah jalur yang diekspos.
- Core native tidak dikompilasi ulang oleh workflow APK ini: upstream membawa prebuilt `.so`. Perubahan core C/C++ memerlukan proses rebuild native terpisah yang dijelaskan upstream.
- Build cloud belum dijalankan oleh pembuat paket ini, dan hasil build belum diuji di perangkat fisik.

## Uji minimal setelah instalasi

Ikuti `docs/TEST_PLAN_30FPS_ID.md`. Catat model HP, versi Android, RAM kosong sebelum bermain, game yang diuji, FPS yang terlihat, crash/layar hitam, dan kondisi panas. Jangan mengubah clock/kernel dengan aplikasi tidak dikenal.
