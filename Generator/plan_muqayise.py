#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nazirlik planı ilə məktəb planını müqayisə edir."""
import argparse,csv,sys
from pathlib import Path
from openpyxl import load_workbook

def read(path):
    p=Path(path)
    if p.suffix.lower()==".xlsx":
        ws=load_workbook(p,data_only=True)[load_workbook(p,data_only=True).sheetnames[0]]
        rows=list(ws.iter_rows(values_only=True)); h=rows[0]
        return [dict(zip(h,r)) for r in rows[1:] if any(v is not None for v in r)]
    with p.open(encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))

def mp(rows):
    d={}
    for r in rows:
        d[(str(r.get("sinif","")),str(r.get("fen_kod","")))]=int(float(r.get("heftelik_saat",0) or 0))
    return d

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--nazirlik",default="Tədris_planları/nazirlik_tedris_plani_2026_2027.csv")
    ap.add_argument("--mekteb",default="Tədris_planları/mekteb_tedris_plani.csv")
    ap.add_argument("--cixis",default="Hazır_cədvəl/plan_muqayisesi.json")
    a=ap.parse_args()
    A=mp(read(a.nazirlik)); B=mp(read(a.mekteb)); keys=sorted(set(A)|set(B),key=lambda x:(int(x[0]),x[1]))
    out=[]
    for s,c in keys:
        x=A.get((s,c),0); y=B.get((s,c),0)
        if x!=y: out.append({"sinif":s,"fen_kod":c,"nazirlik":x,"mekteb":y,"ferq":y-x})
    import json
    Path(a.cixis).parent.mkdir(parents=True,exist_ok=True)
    json.dump({"ferqler":out,"say":len(out)},open(a.cixis,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    for d in out: print(f"{d['sinif']:>2} {d['fen_kod']:<5} nazirlik={d['nazirlik']:>2} mekteb={d['mekteb']:>2} ferq={d['ferq']:+d}")
    print(f"✓ {a.cixis} ({len(out)} fərq)")

if __name__=="__main__": main()
