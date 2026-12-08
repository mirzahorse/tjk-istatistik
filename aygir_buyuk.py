#!/usr/bin/env python3
"""Aygırların yavrularının Grup (G1-G3) ve KV koşularındaki birincilikleri + genel start/birincilik.
Kullanım: python3 aygir_buyuk.py klasör > çıktı.json"""
import collections, glob, json, os, re, sys
import parse_tjk as p
D = collections.defaultdict(lambda: {"st": 0, "w": 0, "G": collections.Counter(), "KV": 0, "bw": 0, "yavru": set()})
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.csv"))):
    for r in p.parse_file(f):
        b = (r["baba"] or "").upper().split(" (")[0].strip()
        if not b: continue
        s = D[b]; s["st"] += 1; s["yavru"].add(r["at"])
        if r["sira"] != 1: continue
        s["w"] += 1
        sn = str(r["sinif"]); g = re.match(r"G\s*(\d)", sn)
        if g: s["G"][g.group(1)] += 1; s["bw"] += 1
        elif sn.startswith("KV"): s["KV"] += 1; s["bw"] += 1
json.dump({b: {"st": s["st"], "w": s["w"], "G": dict(s["G"]), "KV": s["KV"], "bw": s["bw"], "yavru": len(s["yavru"])} for b, s in D.items()}, sys.stdout, ensure_ascii=False)
