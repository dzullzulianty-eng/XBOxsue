# Rencana validasi performa 30 FPS — XBOX G88 EDITION

## Jangan langsung menyatakan “stabil”

Uji satu game pada satu waktu. Keberhasilan pemasangan atau tampilan menu bukan bukti bahwa game berjalan stabil. Pada emulator, FPS bergantung pada game, driver GPU, suhu, memori, dan status kompatibilitas.

## Data perangkat sebelum tes

- Merek/model HP:
- SoC: Helio G80 / G88 / lainnya:
- GPU dan driver:
- Versi Android:
- RAM total / RAM tersedia sebelum tes:
- Vulkan versi/dukungan terdeteksi:
- Build GitHub Actions / commit:
- Nama game dan sumber dump legal:

## Prosedur per game

1. Restart HP jika RAM tersedia sangat rendah; tutup aplikasi berat lain.
2. Gunakan profil grafis native yang paling ringan bila core/game menyediakan pilihan tersebut. Jangan menganggap menu XBOX G88 mempunyai setting internal resolution jika memang belum tersedia.
3. Jalankan game dan tunggu kompilasi/cache awal selesai.
4. Uji adegan yang sama 10 menit. Catat FPS produced/presented dari penghitung di layar, bukan angka perkiraan.
5. Ulangi satu kali setelah jeda singkat untuk mengecek konsistensi.
6. Uji pause/resume dan kembali ke Home secara terpisah, karena siklus lifecycle/pause dapat menyebabkan masalah di core eksperimental.
7. Hentikan pengujian jika aplikasi crash berulang, perangkat menunjukkan peringatan panas, atau performa menurun tajam akibat throttling.

## Kriteria hasil

- **Lulus awal 30 FPS:** adegan uji dapat mempertahankan sekitar 30 FPS pada sebagian besar pengukuran selama 10 menit, audio/input normal, tidak ada crash atau grafis rusak.
- **Belum lulus:** sering berada jauh di bawah 30 FPS, hitch berat, audio terputus, freeze, layar hitam, atau restart emulator dibutuhkan.
- **Tidak ada generalisasi:** hasil satu game tidak mewakili game lain.

Isi satu baris per pengujian di `tests/benchmark_template.csv`. Angka FPS harus benar-benar diukur.

## Batas keselamatan

Tidak ada opsi overclock CPU/GPU dari Java. Jangan memakai root script, kernel tweak, atau driver acak sebagai syarat menjalankan aplikasi. Fokus pada driver bawaan yang stabil, Vulkan, temperatur, dan game-per-game test.
