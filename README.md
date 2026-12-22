# Latihan CPNS — Trainer SKD

Aplikasi web statis untuk latihan Seleksi Kompetensi Dasar (SKD) CPNS:
TWK, TIU (verbal, numerik, figural), TKP, dan simulasi berwaktu.

## Komposisi mengikuti SKD resmi

- Simulasi: **110 soal / 100 menit** — TWK 30 · TIU 35 · TKP 45
  (Kepmen PANRB No. 674/2026; komposisi dapat berubah tiap periode — cek pengumuman resmi).
- Nilai maks 550 (TWK 150 · TIU 175 · TKP 225); papan hasil menampilkan perkiraan nilai SKD.
- Passing grade formasi umum: TWK 65 · TIU 80 · TKP 166, total minimal 305.

## Fitur

- **SKB — Wawasan Bidang (Dosen)**: 25 soal PG untuk persiapan SKB formasi dosen
  (ujian dilaksanakan satu hari dengan SKD): Tri Dharma & regulasi dosen
  (PP 60/1999, UU 14/2005, PermenPANRB 46/2011, jalur sertifikasi PEP),
  jabatan fungsional & angka kredit, SN-Dikti (Permendikbud 3/2020,
  Permendikbudristek 53/2021 — RPS, CPMK, asesmen), akreditasi BAN-PT & AAA,
  taksonomi Bloom, metode pembelajaran (PjBL, kelas terbalik), EYD V,
  metodologi penelitian, Kampus Merdeka, dan SINTA. Latihan SKB TIDAK
  dihitung di latihan campuran; akurasinya tampil terpisah di dashboard.

- **Bank 471 soal**: TWK 196 · TIU 137 (verbal 34 + numerik 58 + figural 58) · TKP 92 berbobot 1–5 · SKB dosen 33.
  Soal figural setingkat ujian: 58 soal — deret polos, analogi dua gambar (A:B :: C:?),
  matriks 2×2, dan pola dua dimensi (rotasi + arsiran/titik serentak) tanpa petunjuk pola.
  Soal bertanda ★ = pola yang lazim sering keluar (perkiraan, bukan jaminan).
  Soal TWK tambahan dipanen dari koleksi DPP ADAPI 2026, lalu diaudit manual:
  kunci yang keliru dikoreksi, soal kedaluwarsa/ambigu dibuang; 112 soal berformat 5 opsi (A–E).
  Termasuk 12 soal aktual (id AKT) yang dikurasi Desember 2026 dari dokumen resmi:
  Kepmen PANRB 674/2026 (4 konsensus kebangsaan, komposisi 110/100), jadwal BKN
  (SKD 2–21 Feb 2027, 154.052 formasi), PHTC & Kabinet Merah Putih, MBG/BGN, IKN,
  serta kasus netralitas & hoaks. Ditambah 12 butir TKP situasional kontemporer (id AKTKP):
  kolaborasi program prioritas, layanan digital & lansia, anti-hoaks kanal resmi, tata kelola AI,
  perlindungan data warga, layanan adil, hemat lingkungan, pendampingan koperasi desa, adaptasi.
  Diperbarui berkala mengikuti berita resmi.
  **Pemisahan jalur**: 114 soal hasil panenan hanya dipakai di Simulasi SKD;
  latihan TWK/TIU/TKP tetap memakai bank inti yang dikurasikan.
- **Rotasi soal**: prioritas soal paling jarang dikerjakan + posisi jawaban diacak tiap sesi.
- **Simulasi ala SKD**: meminta nama peserta dulu (untuk kartu hasil), komposisi & timer
  persis ujian asli (110 soal / 100 menit), papan skor per tes + perkiraan nilai /550.
  Hasil simulasi **diarsipkan per nama peserta** (maks 50 terakhir, hanya di perangkat ini)
  dan bisa dilihat kapan pun di halaman Profil → Riwayat simulasi SKD; tidak memengaruhi dashboard.
- **Dashboard performa**: hanya mengukur TWK, TIU, TKP (simulasi tidak dihitung) — akurasi,
  tren sesi, aktivitas 7 hari, streak, rekomendasi fokus.
- **Tips & Trik**: tab SKD (peta tes, pembagian waktu), TWK, TIU, TKP dengan diagram.
  Diperkaya dari koleksi DPP ADAPI 2026: kamus rumus cepat & daftar jebakan umum TIU,
  serta kamus 12 jenis soal TKP beserta cara memilih jawaban bernilai 5.
- **Latihan fleksibel**: pilih jumlah soal per sesi (10/20/30/Semua) dan filter
  ★ sering keluar / belum disentuh / ulangi yang salah — tersedia juga di 3 kartu
  sub-TIU (Verbal · Numerik · Figural) dengan bar akurasi terpisah.
- **Filter layar review**: setelah sesi, tampilkan semua / hanya salah / hanya yang ditandai ragu.
- **Backup & restore**: export/import JSON seluruh progres semua profil di halaman Profil.
- **Pasang di HP & offline**: PWA (manifest + service worker) — app terbuka penuh tanpa internet.
- **Mode gelap**: tombol 🌙 di menu, pilihan tersimpan per perangkat.
- **Flashcard wawancara**: di tab Tips SKB — pertanyaan tampil, arah jawaban baru terbuka setelah Anda mencoba menjawab.
- **Semua soal beropsi A–E** (471/471): pengecoh kelima ditambah tanpa mengubah kunci jawaban; kunci figural F22 & F45 dikoreksi agar sesuai pembahasannya.
- **Tag 21 sub-materi**: tiap soal diberi label materi (mis. "TIU · Numerik · Deret Angka") yang tampil sebagai chip di layar soal dan bisa dipakai memfilter latihan lewat dropdown "Materi".
- **Validasi bank otomatis**: `python validate_banks.py` mengecek id duplikat, kunci, bobot TKP 1–5, dan token gambar figural.
- **Tab Tips SKB**: bank 18 pertanyaan wawancara formasi dosen dengan arah jawaban
  (klik untuk membuka — latih diri menjawab dulu sebelum mengintip), struktur
  microteaching 10–15 menit, kesan yang dinilai penguji, dan daftar kesalahan
  yang menurunkan nilai.
- **Profil multi-pengguna**: beberapa orang bisa latihan di perangkat yang sama,
  data tiap orang terpisah. Tanpa login, tanpa akun, tanpa server.
- **Bagikan hasil/progres**: ringkasan tersalin siap tempel ke WhatsApp, lengkap dengan link situs.
- Tema terang tetap.

## Privasi & data

- Progres latihan tersimpan di browser masing-masing (localStorage), **tidak dikirim ke mana pun**.
- Profil hanya berlaku per perangkat — tidak ada sinkronisasi antar perangkat (keputusan desain:
  situs tetap statis tanpa backend).
- Soal disusun untuk latihan, gaya mengikuti SKD, bukan soal resmi BKN.

## Jalankan lokal

`python -m http.server 8010` di folder ini (atau `start.bat`), lalu buka http://localhost:8010

Halaman online: https://agritriansyahstkipinvada-lgtm.github.io/latihan-cpns/
