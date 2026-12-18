# Catatan Arsitektur

Kondisi Desember 2026: seluruh app ada di `index.html` (±1.700 baris / ~110 KB) +
7 bank JSON + `sw.js` + `manifest.json`. Ini tetap sengaja: tanpa build step,
deploy = push, dan semua fitur sudah teruji end-to-end.

## Kapan harus memecah file
Pecah ke `style.css` + `app.js` BILA salah satu terpenuhi:
- `index.html` melampaui ±2.500 baris atau ±160 KB;
- akan ada modul besar berikutnya (mis. pembahasan per-bab, editor soal, rekap PDF);
- dua orang mulai mengedit file yang sama secara bersamaan.

## Cara memecah (rencana siap pakai)
1. Pindahkan seluruh isi `<style>...</style>` ke `style.css`, ganti dengan
   `<link rel="stylesheet" href="style.css">`.
2. Pindahkan isi `<script>...</script>` terakhir ke `app.js`, ganti dengan
   `<script src="app.js" defer></script>`.
3. Tambahkan keduanya ke `ASSETS` di `sw.js` DAN naikkan nama cache
   (`cpns-v1` → `cpns-v2`) agar pengguna lama mendapat versi baru.
4. Uji: boot, drill, simulasi, tema, PWA offline (DevTools > Application).

Perhatian: `validate_banks.py` membaca blok `const FIG` dari `index.html` —
setelah pemecahan, arahkan ke `app.js` (konstanta `INDEX` di skrip).
