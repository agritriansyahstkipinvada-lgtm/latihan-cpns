# Latihan CPNS — Trainer SKD

Aplikasi web statis untuk latihan Seleksi Kompetensi Dasar (SKD) CPNS:
TWK, TKU verbal, numerik, figural, plus simulasi berwaktu.

- Soal disusun untuk latihan, gaya mengikuti SKD, bukan soal resmi BKN.
- Tema terang tetap; rotasi soal selalu berbeda (prioritas soal paling jarang dikerjakan + acak posisi jawaban).
- Dashboard performa: akurasi keseluruhan, akurasi per kategori, tren skor sesi terakhir,
  aktivitas 7 hari, streak harian, dan rekomendasi kategori fokus — semuanya dari data lokal.
- Progres latihan tersimpan di browser masing-masing (localStorage), tidak dikirim ke mana pun.
- Jalankan lokal: `python -m http.server 8010` di folder ini, lalu buka http://localhost:8010

Halaman online: https://agritriansyahstkipinvada-lgtm.github.io/latihan-cpns/
