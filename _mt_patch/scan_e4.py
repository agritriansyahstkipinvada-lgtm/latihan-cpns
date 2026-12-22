# -*- coding: utf-8 -*-
"""Scan fig_E.json plans against bank questions for violations (1) & (2)."""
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
        if q.get("cat") == "figural":
            qmap[q["id"]] = q

fig_E = json.load(open(BASE + "/_mt_patch/fig_E.json", encoding="utf-8"))
plans = fig_E["opsi_E"]

fig_ids = ["F%02d" % i for i in range(1, 56)] + ["TIU-H08", "TIU-H09", "TIU-H10"]

# questions of type fig-beda / fig-analogi (relational — rule 3 needs care)
print("=== per-question audit ===")
hard_ids = []
for fid in fig_ids:
    q = qmap[fid]
    p = plans[fid]
    mt = q.get("mt")
    a_idx = q["a"]
    key = q["opts"][a_idx]
    dup = None
    if p in q["opts"]:
        dup = q["opts"].index(p)
    flag = ""
    if dup is not None:
        flag = " <-- DUPLICATE(A-D)"
    if mt in ("fig-beda", "fig-analogi"):
        hard_ids.append(fid)
    print("%s [%s] a=%d(%s) E=%s%s" % (fid, mt, a_idx, key, p, flag))

print()
print("hard (fig-beda/fig-analogi):", hard_ids)
print("duplicates:", [f for f in fig_ids if plans[f] in qmap[f]["opts"]])
