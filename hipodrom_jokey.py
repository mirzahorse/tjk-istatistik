#!/usr/bin/env python3
"""Bir hipodromda jokeylerin yıllara göre birincilik, binme, ilk üç ve kazandırdığı ikramiye toplamları.
Kullanım: python3 hipodrom_jokey.py İzmir klasör1 [klasör2 ...]  -> <sehir>_jokey.json ve ekrana özet"""
import collections, glob, json, os, sys
import parse_tjk as p
sehir, klasorler = sys.argv[1], sys.argv[2:]
J = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0, 0]))
gun = collections.Counter(); kosu = collections.Counter(); gor = set()
for k in klasorler:
    for f in sorted(glob.glob(os.path.join(k, f"*_{sehir}.csv"))):
        if os.path.basename(f) in gor: continue
        gor.add(os.path.basename(f))
        rs = p.parse_file(f)
        if not rs: continue
        y = rs[0]["tarih"][:4]; gun[y] += 1; kosu[y] += len({r["kosu_no"] for r in rs})
        for r in rs:
            if not r["jokey"]: continue
            v = J[r["jokey"]][y]; v[0] += 1
            if r["sira"] == 1: v[1] += 1
            if r["sira"] in (1, 2, 3): v[2] += 1
            v[3] += r["kazanc"] or 0
cikti = {"sehir": sehir, "gun": dict(gun), "kosu": dict(kosu), "jokey": {j: {y: v for y, v in sorted(ys.items())} for j, ys in J.items()}}
json.dump(cikti, open(f"{sehir}_jokey.json", "w", encoding="utf-8"), ensure_ascii=False)
print("YIL", dict(sorted(gun.items())), "KOSU", dict(sorted(kosu.items())))
top = sorted(((j, [sum(v[i] for v in ys.values()) for i in range(4)]) for j, ys in J.items()), key=lambda x: -x[1][1])[:25]
for j, t in top: print(f"SATIR|{j}|{t[1]}|{t[0]}|{t[2]}|{round(t[3])}|" + ",".join(f"{y}:{v[1]}" for y, v in sorted(J[j].items())))
