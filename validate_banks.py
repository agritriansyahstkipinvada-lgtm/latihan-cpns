#!/usr/bin/env python3
"""Validator bank soal Trainer CPNS.

Pemakaian:  python validate_banks.py            (validasi, ringkas)
            python validate_banks.py --detail   (tampilkan semua soal bermasalah)

Cek yang dilakukan:
1. JSON tiap bank valid & tiap soal punya field minimal (id, cat, q, opts, a, exp).
2. Tidak ada id duplikat lintas semua bank.
3. Indeks kunci `a` valid (0 <= a < len(opts)).
4. TKP: wajib punya bobot w sepanjang opts, semua nilai 1..5, dan w[a] == 5.
5. Token gambar di soal figural (di dalam <div class="figrow">...</div>)
   semuanya terdefinisi di dict FIG pada index.html.
6. Numerik: field exp wajib terisi (>= 20 karakter).
7. Ringkasan jumlah per kategori.
Exit code 0 = semua lolos, 1 = ada masalah.
"""
import json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
BANKS = sorted(BASE.glob("cpns_bank_*.json"))
INDEX = BASE / "index.html"

def fig_keys():
    """Ambil semua nama token yang didefinisikan di const FIG = {...}; pada index.html."""
    s = INDEX.read_text(encoding="utf-8")
    m = re.search(r"const FIG\s*=\s*\{[\s\S]*?\n\};", s)
    if not m:
        return set(), "blok const FIG tidak ditemukan di index.html"
    # kunci = KATA_BESAR diikuti ':' di dalam blok (meliputi definisi beberapa token per baris)
    return set(re.findall(r"([A-Z][A-Z0-9_]+)\s*:", m.group(0))), None

def main(detail=False):
    errs, warns = [], []
    allq, seen_ids = [], {}
    for f in BANKS:
        try:
            arr = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            errs.append(f"{f.name}: JSON rusak — {e}")
            continue
        for q in arr:
            qid = q.get("id", "?")
            allq.append(q)
            if qid in seen_ids:
                errs.append(f"{f.name}:{qid} — id duplikat (juga di {seen_ids[qid]})")
            else:
                seen_ids[qid] = f.name
            for fld in ("id", "cat", "q", "opts", "a", "exp"):
                if fld not in q:
                    errs.append(f"{f.name}:{qid} — field '{fld}' hilang")
            opts = q.get("opts") or []
            if len(opts) < 3 or len(opts) > 5:
                errs.append(f"{f.name}:{qid} — jumlah opsi di luar 3..5 ({len(opts)})")
            a = q.get("a")
            if not isinstance(a, int) or not (0 <= a < len(opts)):
                errs.append(f"{f.name}:{qid} — indeks kunci tidak valid: {a!r} (opsi {len(opts)})")
            if q.get("cat") == "tkp":
                w = q.get("w")
                if not isinstance(w, list) or len(w) != len(opts):
                    errs.append(f"{f.name}:{qid} — TKP tanpa bobot lengkap (w {len(w) if isinstance(w,list) else w!r} vs opsi {len(opts)})")
                else:
                    if not all(isinstance(x, (int, float)) and 1 <= x <= 5 for x in w):
                        errs.append(f"{f.name}:{qid} — ada bobot di luar 1..5: {w}")
                    if isinstance(a, int) and 0 <= a < len(w) and w[a] != 5:
                        errs.append(f"{f.name}:{qid} — kunci (a={a}) bobotnya {w[a]}, bukan 5")
            if q.get("cat") == "numerik" and len(str(q.get("exp", ""))) < 20:
                errs.append(f"{f.name}:{qid} — pembahasan numerik terlalu pendek/kosong")
            # token FIG di dalam figrow
            qtext = str(q.get("q", ""))
            for fm in re.finditer(r'<div class="figrow">([\s\S]*?)</div>', qtext):
                for tok in fm.group(1).split():
                    if not re.fullmatch(r"[A-Z][A-Z0-9_]*", tok):
                        warns.append(f"{f.name}:{qid} — token aneh di figrow: {tok!r}")
                    elif tok not in FIGSET:
                        errs.append(f"{f.name}:{qid} — token FIG tidak terdefinisi: {tok}")

    from collections import Counter
    cats = Counter(q.get("cat", "?") for q in allq)
    tkp_n = cats.get("tkp", 0)
    sim_only = sum(1 for q in allq if q.get("cat") == "TWK" and q["id"].startswith("TWKX"))
    print(f"Bank : {', '.join(f.name for f in BANKS)}")
    print(f"Soal : {len(allq)} total | per kategori: " + ", ".join(f"{k}={v}" for k, v in sorted(cats.items())))
    print(f"Pool latihan (tanpa TWKX sim-only {sim_only}): {len(allq) - sim_only}")
    print(f"TKP  : {tkp_n} butir (simulasi memakai 45 = {round(45/max(tkp_n,1)*100)}% pool)")
    if warns:
        print(f"\n[PERINGATAN] {len(warns)}:")
        for w in warns[:10]: print("  -", w)
        if len(warns) > 10: print(f"  ... dan {len(warns)-10} lagi")
    if errs:
        print(f"\n[GAGAL] {len(errs)} masalah:")
        show = errs if detail else errs[:20]
        for e in show: print("  -", e)
        if not detail and len(errs) > 20: print(f"  ... gunakan --detail untuk semua ({len(errs)-20} lagi)")
        sys.exit(1)
    print("\nSEMUA CEK LOLOS ✓")

FIGSET, fig_err = fig_keys()
if fig_err:
    print("[FATAL]", fig_err); sys.exit(1)
if __name__ == "__main__":
    main(detail="--detail" in sys.argv)
