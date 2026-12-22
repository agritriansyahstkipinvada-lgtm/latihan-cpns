# Gabungkan usulan opsi E dari subagent ke bank soal + naikkan cache SW.
# Pemakaian: python _mt_patch/merge_e.py
import json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PATCH = BASE / "_mt_patch"

def load(name):
    p = PATCH / name
    if not p.exists():
        return []
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[PERINGATAN] {name} JSON rusak: {e}")
        return []

# Kumpulkan usulan dari semua file e_opt_*.json (dan e_options.json sebagai fallback)
entries = {}
dup = 0
for f in sorted(PATCH.glob("e_opt_*.json")) + ([PATCH/"e_options.json"] if (PATCH/"e_options.json").exists() else []):
    for ent in load(f.name):
        if not isinstance(ent, dict) or "id" not in ent or "e" not in ent:
            continue
        eid, e = ent["id"], str(ent["e"]).strip()
        if not e:
            continue
        if eid in entries and entries[eid]["e"] != e:
            dup += 1  # konflik isi: entri pertama menang (tidak ditimpa)
            continue
        entries.setdefault(eid, {"e": e, "w": ent.get("w_usulan", 1), "src": f.name})

# Terapkan ke bank
applied, keyfix = [], 0
for f in sorted(BASE.glob("cpns_bank_*.json")):
    arr = json.loads(f.read_text(encoding="utf-8"))
    changed = False
    for q in arr:
        ent = entries.get(q["id"])
        if ent and len(q["opts"]) == 4:
            q["opts"].append(ent["e"])
            if q["cat"] == "tkp":
                w = q.get("w") or []
                val = 1 if int(ent.get("w", 1)) not in (1, 2) else int(ent.get("w", 1))
                w.append(val)
                q["w"] = w
            applied.append(q["id"])
        # perbaikan kunci figural F22/F45 diterapkan terpisah (lihat bawah)
    if changed:
        pass
    # tulis ulang hanya bila ada perubahan
    before = json.dumps(arr, ensure_ascii=False, sort_keys=True)
    # deteksi perubahan: bandingkan dengan ulang baca tidak mungkin; gunakan penanda
    if any(q["id"] in entries and len(q["opts"]) == 5 for q in arr):
        f.write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in arr) + "\n]", encoding="utf-8")

# Perbaikan kunci F22 (a: 1->2) dan F45 (a: 0->1)
FIX = {"F22": 2, "F45": 1}
for f in sorted(BASE.glob("cpns_bank_*.json")):
    arr = json.loads(f.read_text(encoding="utf-8"))
    ch = False
    for q in arr:
        if q["id"] in FIX and q["a"] != FIX[q["id"]]:
            q["a"] = FIX[q["id"]]
            ch = True; keyfix += 1
    if ch:
        f.write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in arr) + "\n]", encoding="utf-8")

# Naikkan cache SW
sw = BASE / "sw.js"
t = sw.read_text(encoding="utf-8")
m = re.search(r'const CACHE = "(cpns-v\d+)";', t)
if m:
    nv = "cpns-v" + str(int(m.group(1).split("-v")[1]) + 1)
    sw.write_text(t.replace(f'const CACHE = "{m.group(1)}";', f'const CACHE = "{nv}";'), encoding="utf-8")
    print(f"SW: {m.group(1)} -> {nv}")

print(f"Opsi E diterapkan: {len(applied)} soal | konflik dilewati: {dup} | kunci diperbaiki: {keyfix}")
sisa4 = []
for f in sorted(BASE.glob("cpns_bank_*.json")):
    for q in json.loads(f.read_text(encoding="utf-8")):
        if len(q["opts"]) == 4:
            sisa4.append(q["id"])
print(f"Soal yang masih 4 opsi setelah merge: {len(sisa4)} {sisa4[:20]}")
if sisa4:
    print("[KURANG] masih ada soal tanpa opsi E — cek _mt_patch/e_opt_*.json")
    sys.exit(2)
print("MERGE SELESAI")
