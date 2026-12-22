# -*- coding: utf-8 -*-
"""Build e_opt_4.json (FINAL): 12 AKTKP + 58 figural E-options, rule-checked."""
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = r"C:/Users/agri_/PROJECT_IT/cpns_trainer"

banks = {}
for name in ("a", "b", "c", "f"):
    with open(BASE + f"/cpns_bank_{name}.json", encoding="utf-8") as fh:
        banks[name] = json.load(fh)

qmap = {}
for name in ("a", "b", "c"):
    for q in banks[name]:
        qmap[q["id"]] = q
for q in banks["f"]:
    qmap[q["id"]] = q

fig_E = json.load(open(BASE + "/_mt_patch/fig_E.json", encoding="utf-8"))
plans = fig_E["opsi_E"]

fig_ids = ["F%02d" % i for i in range(1, 56)] + ["TIU-H08", "TIU-H09", "TIU-H10"]
akt_ids = ["AKTKP%02d" % i for i in range(1, 13)]

VALID = set("""ARROW_0 ARROW_90 ARROW_180 ARROW_270 ARROW_DOT_0 ARROW_DOT_90 ARROW_DOT_180
ARROW_DOT_270 BAR_20 BAR_44 BAR_52 BAR_56 BARS_20_32_44 BARS_56_44_32 CIRCLE DOT1 DOT2 DOT3
DOT4 DOT5 DOT_EDGE_SQUARE DOT_ON_EDGE HALF_SQUARE HEPTAGON HEXAGON INSIDE_CIRCLE INSIDE_SQUARE
INSIDE_TRIANGLE LETTER_B LETTER_F LETTER_F_MIR LETTER_F_ROT LETTER_F_UP LETTER_P LETTER_P_MIR
LETTER_P_UP LETTER_Q NEEDLE_0 NEEDLE_45 NEEDLE_90 NEEDLE_135 NEEDLE_180 NEEDLE_225 OUTSIDE_TRIANGLE
PENTAGON POS_BL POS_BR POS_TL POS_TR SQUARE SQUARE_FILLED TRI_EQUIL TRI_HALF_FILLED TRI_RIGHT
TWO_DOTS""".split())

# Glyph-equivalence classes (dari definisi SVG index.html): token yang dirender identik.
ALIAS = {"LETTER_Q": "LETTER_P_MIR"}  # scale(-1,1) translate(-72,0) pada P — glyph sama persis

# OVERRIDES: id -> (token_final, alasan)
OVERRIDES = {
    "F02": ("HEXAGON", "Plan SQUARE_FILLED berarsir -> calon jawaban kedua 'tidak sejenis' (beda dimensi isian dari keempat opsi); diganti HEXAGON polos beraturan, sejenis mayoritas simetris."),
    "F03": ("TWO_DOTS", "Plan DOT5 duplikat opsi B; diganti TWO_DOTS (2 titik vertikal, jelas bukan kelanjutan 1-2-3-4; glyph berbeda dari DOT2)."),
    "F04": ("INSIDE_SQUARE", "Plan INSIDE_CIRCLE menyalin figur acuan yang ditampilkan di soal; diganti INSIDE_SQUARE (salah bangun untuk 'pola sama pada segitiga', jelas bukan jawaban)."),
    "F05": ("BARS_56_44_32", "Plan BARS_20_32_44 identik dengan gambar deret yang sudah ditampilkan; diganti grup tiga batang menurun yang jelas bukan kelanjutan tunggal (benar BAR_56)."),
    "F06": ("HEPTAGON", "Plan TRI_RIGHT polos tak beraturan berisiko jadi kandidat kedua fig-beda; diganti HEPTAGON polos beraturan, sejenis mayoritas bersisi lurus."),
    "F07": ("CIRCLE", "Plan POS_TL duplikat opsi B (semua POS_* terpakai di A-D); diganti CIRCLE yang jelas bukan jawaban posisi 2x2."),
    "F09": ("SQUARE_FILLED", "Plan SQUARE menyalin suku deret di gambar soal; diganti SQUARE_FILLED (berarsir dan 4 sisi, jelas bukan kelanjutan 3-4-5-6)."),
    "F12": ("NEEDLE_225", "Plan NEEDLE_180 menyalin suku pertama deret di soal; diganti NEEDLE_225 (melompat mundur melewati awal, jelas bukan 45)."),
    "F14": ("TRI_EQUIL", "Plan HEPTAGON persis kunci (a=1); diganti TRI_EQUIL (3 sisi, suku sebelum awal deret 4-5-6-7, jelas salah)."),
    "F15": ("BARS_20_32_44", "Plan BAR_44 duplikat opsi B; semua BAR_* tunggal sudah jadi opsi, diganti grup tiga batang naik (beda tipe dari kelanjutan benar BAR_20)."),
    "F16": ("SQUARE", "Plan POS_TL duplikat opsi A; diganti SQUARE yang jelas bukan jawaban posisi 2x2."),
    "F17": ("LETTER_F", "Plan LETTER_B duplikat opsi D; diganti LETTER_F (huruf lain, jelas bukan cermin huruf P)."),
    "F18": ("INSIDE_CIRCLE", "Plan INSIDE_SQUARE menyalin figur acuan soal; diganti INSIDE_CIRCLE (salah bangun untuk 'pola sama pada segitiga')."),
    "F19": ("HEXAGON", "Plan TRI_RIGHT polos tak beraturan berpotensi kandidat kedua fig-beda polos-vs-arsir; diganti HEXAGON polos beraturan, sejenis mayoritas polos."),
    "F26": ("LETTER_F_ROT", "Plan LETTER_Q dirender dengan transform SVG yang sama persis dengan LETTER_P_MIR (kunci) -> tampak identik dengan jawaban benar; diganti LETTER_F_ROT (rotasi 90, jelas bukan cermin)."),
    "F30": ("TWO_DOTS", "Plan DOT5 duplikat opsi B; diganti TWO_DOTS (2 titik, melanggar aturan +2 menjadi 4; glyph berbeda dari semua opsi)."),
    "F37": ("DOT1", "Plan TWO_DOTS menyalin persis gambar kedua (contoh aturan) di baris soal; diganti DOT1 (1 titik tanpa bangun, jelas melanggar aturan +1 titik di dalam segitiga)."),
    "F38": ("HALF_SQUARE", "Plan PENTAGON polos -> kandidat 'tidak sejenis' kedua karena odd = satu-satunya tanpa arsiran; diganti HALF_SQUARE (berarsir, sejenis mayoritas berarsir)."),
    "F39": ("NEEDLE_225", "Plan ARROW_DOT_90 duplikat opsi C (semua ARROW_DOT_* terpakai); diganti NEEDLE_225 (keluarga jarum, jelas bukan kelanjutan)."),
    "F40": ("HEXAGON", "Plan TRI_EQUIL menyalin gambar ketiga di baris soal; diganti HEXAGON polos (tanpa arsiran dan salah bangun, jelas bukan 'segitiga terarsir setengah')."),
    "F42": ("LETTER_F_ROT", "Plan LETTER_B duplikat opsi C; diganti LETTER_F_ROT (rotasi 90 pada F, jelas bukan flip vertikal huruf P)."),
    "F45": ("LETTER_F_UP", "Plan DOT3 (figur titik) pada soal 'tidak sejenis' berisi 4 huruf justru menjadi kandidat tidak-sejenis kedua; diganti LETTER_F_UP (huruf hasil operasi, sejenis mayoritas; bukan kunci baik a=0 F_ROT maupun a_baru=1 F)."),
    "F53": ("NEEDLE_0", "Plan DOT5 menyalin suku pertama deret di soal; semua DOT lain sudah terpakai di opsi (DOT2 kunci, DOT1/DOT3/DOT4 opsi); diganti NEEDLE_0 (keluarga jarum, jelas bukan kelanjutan turun ke 2 titik)."),
    "TIU-H09": ("NEEDLE_0", "Plan DOT5 duplikat opsi B; TWO_DOTS juga opsi (C) dan DOT1 ada di gambar soal, jadi diganti NEEDLE_0 (keluarga jarum, jelas bukan kelanjutan ke 4 titik)."),
}

ALASAN_KEEP = {
    "F01": "Panah dengan titik = keluarga beda dari deret panah polos; kelanjutan benar ARROW_270.",
    "F08": "Huruf P sama sekali bukan pencerminan huruf F.",
    "F10": "Melompat dua langkah (+90) dari kelanjutan benar NEEDLE_135.",
    "F11": "Keluarga jarum, bukan panah; jelas bukan kelanjutan deret panah.",
    "F13": "Bertentangan dengan pola naik 2-3-4-5; tidak ada di opsi A-D.",
    "F20": "Keluarga jarum; pola deret panah bolak-balik (benar ARROW_180).",
    "F21": "Segitiga polos bukan keluarga jawaban (persegi terarsir setengah); tidak duplikat opsi.",
    "F22": "Figur titik tanpa hubungan dengan operasi huruf; aman pada kunci lama maupun perbaikan kunci (LETTER_F_ROT).",
    "F23": "Jarum tanpa panah dan titik; jelas bukan kelanjutan keluarga ARROW_DOT.",
    "F24": "Melanggar pola kolom +1 (benar DOT3); tidak ada di opsi A-D.",
    "F25": "Salah bentuk dan salah posisi (titik dalam segitiga); jawaban benar titik di tepi persegi.",
    "F27": "Polos dan beraturan, sejenis mayoritas polos; odd = TRI_HALF_FILLED sehingga tidak mungkin jadi jawaban.",
    "F28": "Melompat +45 ganda dari kelanjutan benar NEEDLE_180.",
    "F29": "Keluarga jarum; jelas bukan jawaban matriks panah (benar ARROW_0).",
    "F31": "Keluarga panah dengan putaran seperempat; tidak memenuhi relasi putar-180 pada huruf.",
    "F32": "Lingkaran tanpa sisi; jelas tidak memenuhi aturan +3 sisi (benar 7 sisi).",
    "F33": "Keluarga jarum; deret panah siklus penuh (benar ARROW_0).",
    "F34": "Bukan hasil +45 dari 180 (benar NEEDLE_225); tidak duplikat opsi.",
    "F35": "Melanggar pola kolom +1 (benar DOT5); tidak ada di opsi A-D.",
    "F36": "Varian huruf P, bukan keluarga huruf F yang ditanya; jelas salah untuk relasi cermin.",
    "F41": "Melanggar pola +1 (benar DOT4); tidak ada di opsi A-D.",
    "F43": "Keluarga jarum; jawaban benar ARROW_0.",
    "F44": "Salah bentuk bangun (harus tetap lingkaran); tidak duplikat opsi.",
    "F46": "Berlawanan arah dengan pola mundur -45 (benar NEEDLE_45); tidak duplikat opsi.",
    "F47": "Melanggar aturan kali-2 (benar DOT2); tidak duplikat opsi.",
    "F48": "Melanggar pola kolom kali-2 (benar DOT4); tidak ada di opsi A-D.",
    "F49": "Keluarga jarum; kelanjutan benar ARROW_0.",
    "F50": "Bangun geometri berarsir tak berhubungan dengan rotasi huruf.",
    "F51": "Titik tepi pada lingkaran: bentuk tidak berganti menjadi persegi (jebakan yang memang ditandai keluarga soal ini); tidak duplikat opsi.",
    "F52": "Persegi berarsir tanpa titik; jelas bukan 'titik di dalam persegi'.",
    "F54": "Huruf; jelas di luar keluarga panah-plus-titik.",
    "F55": "Segitiga tak berhubungan dengan rotasi huruf; tidak duplikat opsi.",
    "TIU-H08": "Melompat +45 dari kelanjutan benar NEEDLE_270; tidak duplikat opsi.",
    "TIU-H10": "Keluarga jarum (glyph lingkaran dial), berbeda dari panah; kelanjutan benar ARROW_180.",
}

AKT = {
    "AKTKP01": ("Menarik diri dari tim dan meminta dipindahkan ke tugas lain agar tidak terlibat perbedaan gaya kerja antarinstansi.",
                "Pasrah/menghindar: keluar dari tim daripada mengelola perbedaan; jelas lebih buruk dari opsi A-D."),
    "AKTKP02": ("Menyalahkan pihak sekolah atas keterlambatan lalu menunggu makanan datang tanpa berbuat apa pun.",
                "Konfrontatif dan pasif: menyalahkan pihak lain tanpa mengelola situasi maupun menjaga layanan."),
    "AKTKP03": ("Membiarkan lansia itu mencoba sendiri di tempat dan mempersilakan pulang bila gagal.",
                "Menghindar: menelantarkan pengguna layanan tanpa pendampingan apa pun."),
    "AKTKP04": ("Membagikan ulang tangkapan layar keliru itu di akun pribadi sambil mengejek warga yang mudah percaya.",
                "Konfrontatif dan merugikan: menyebarkan misinformasi serta merendahkan warga lewat akun pribadi."),
    "AKTKP05": ("Menyerahkan seluruh penyusunan laporan kepada rekan dan tidak melakukan apa pun karena khawatir risiko memakai AI.",
                "Pasrah: membolos tugas dan menggeser beban ke rekan, lebih buruk daripada sekadar menolak AI."),
    "AKTKP06": ("Menyarankan rekan itu menghapus jejak digitalnya agar tidak ada yang mengetahui kejadian tersebut.",
                "Menghindar sekaligus menghalangi penanganan: menutupi pelanggaran perlindungan data."),
    "AKTKP07": ("Menerima ajakan itu dan ikut memasarkan jasa tersebut kepada lebih banyak warga agar keuntungan meningkat.",
                "Ikut melanggar dan memperluas favoritisme; jelas paling buruk bagi keadilan layanan."),
    "AKTKP08": ("Mengabaikan program itu dan terus memakai plastik sekali pakai karena merasa penghematan bukan tanggung jawabnya.",
                "Penghindaran total: menolak berubah dan menyangkal tanggung jawab."),
    "AKTKP09": ("Mengkritik ketidakmampuan pengelola di depan warga lalu menarik diri dari kegiatan pendampingan.",
                "Konfrontatif dan menghindar: merendahkan pengelola lalu meninggalkan tugas pendampingan."),
    "AKTKP10": ("Meninggalkan rapat dan berharap dibicarakan kembali di kesempatan lain tanpa memberi tahu peserta mana pun.",
                "Menghindar: memutus komunikasi saat masalah harus selesai hari itu."),
    "AKTKP11": ("Mengabaikan ketentuan baru dan membiarkan tim terus memakai cara lama sampai muncul masalah.",
                "Pasrah dan lalai: tidak ada upaya adaptasi maupun komunikasi sampai terjadi masalah."),
    "AKTKP12": ("Menerima tawaran itu demi menyenangkan atasan, kemudian membiarkan akun media tidak pernah dikelola.",
                "Pasrah dan tidak jujur: menerima amanah tanpa niat mengerjakan, lebih buruk dari opsi lain."),
}

result = []
changes = []

for fid in fig_ids:
    q = qmap[fid]
    opts = q["opts"]
    key = opts[q["a"]]
    if fid in OVERRIDES:
        tok, alasan = OVERRIDES[fid]
        changes.append("%s: %s->%s" % (fid, plans[fid], tok))
    else:
        tok = plans[fid]
        alasan = ALASAN_KEEP[fid]
    tok_eff = ALIAS.get(tok, tok)  # kelas glyph efektif
    assert tok in VALID, fid
    assert tok not in opts, "dup %s" % fid
    assert tok != key, "key %s" % fid
    # cek alias glyph: E tidak boleh tampak identik dengan opsi mana pun / kunci
    opt_eff = {ALIAS.get(o, o) for o in opts}
    assert tok_eff not in opt_eff, "alias %s" % fid
    result.append({"id": fid, "e": tok, "alasan": alasan})

for aid in akt_ids:
    q = qmap[aid]
    opts = q["opts"]
    w = q["w"]
    e_text, alasan = AKT[aid]
    assert len(w) == 4 and w.count(5) == 1 and w.index(5) == q["a"], aid
    assert e_text not in opts, aid
    assert len(opts) == 4, aid
    result.append({"id": aid, "e": e_text, "w_usulan": 1, "alasan": alasan})

assert len(result) == 70, len(result)
ids = [r["id"] for r in result]
assert len(set(ids)) == 70
fig_entries = [r for r in result if r["id"] in fig_ids]
akt_entries = [r for r in result if r["id"] in akt_ids]
assert len(fig_entries) == 58 and len(akt_entries) == 12

out = BASE + "/_mt_patch/e_opt_4.json"
with open(out, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=1)

print("WROTE", out)
print("entries:", len(result), "| figural:", len(fig_entries), "| aktkp:", len(akt_entries))
print("changes:", len(changes))
for c in changes:
    print(" ", c)

# Pass verifikasi independen dari disk
chk = json.load(open(out, encoding="utf-8"))
assert len(chk) == 70
bad = []
for r in chk:
    if r["id"].startswith("AKTKP"):
        continue
    q = qmap[r["id"]]
    t = ALIAS.get(r["e"], r["e"])
    if r["e"] in q["opts"] or r["e"] == q["opts"][q["a"]] or r["e"] not in VALID:
        bad.append(r["id"])
    if t in {ALIAS.get(o, o) for o in q["opts"]}:
        bad.append(r["id"] + "(alias)")
    if q["mt"] in ("fig-beda", "fig-analogi") and t == q["opts"][q["a"]]:
        bad.append(r["id"] + "(key2)")
print("independent recheck violations:", bad if bad else "NONE")
