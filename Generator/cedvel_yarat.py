#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Məktəb Excel-lərindən tam dərs cədvəli yaradır və Hazır_cədvəl-ə yazır."""
import argparse, csv, re, shutil, subprocess, sys, tempfile
from datetime import date
from pathlib import Path
from openpyxl import load_workbook

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"Gələn_EXSEL"/"Gələn_EXSEL-lər"
OUT=ROOT/"Hazır_cədvəl"
SOLVER=ROOT/"Generator"/"02b_cedvel_qur.py"
QAYDALAR=ROOT/"Generator"/"qaydalar"/"cedvel_qaydalari.json"
PLAN=ROOT/"Tədris_planları"/"nazirlik_tedris_plani_2026_2027.csv"

def slug(s):
    s=s.lower().replace("ə","e").replace("ı","i").replace("ö","o").replace("ü","u").replace("ç","c").replace("ş","s").replace("ğ","g")
    return re.sub(r"[^a-z0-9]+","_",s).strip("_") or "mekteb"

def read_table(path):
    if path.suffix.lower()==".xlsx":
        wb=load_workbook(path,data_only=True); ws=wb[wb.sheetnames[0]]
        rows=list(ws.iter_rows(values_only=True))
        head=[str(x).strip() if x is not None else "" for x in rows[0]]
        return [dict(zip(head,r)) for r in rows[1:] if any(v is not None for v in r)]
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def room_type(t):
    x=str(t or "").lower()
    for k,v in [("fizika","fizika"),("kimya","kimya"),("biologiya","biologiya"),
                ("informatika","informatika"),("texnologiya","texnologiya"),
                ("musiqi","musiqi"),("idman","idman"),("fiziki","idman")]:
        if k in x: return v
    return "sinif"

def write_rows(path, head, rows):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(head); w.writerows(rows)

def auto_11(classes, teachers, subjects, plan):
    """Plan + müəllimlərdən 11_sinif_fenleri yaradır."""
    by_grade={}
    for r in plan:
        by_grade.setdefault(str(r.get("sinif","")), []).append(r)
    subj_name={str(r.get("kod","")):str(r.get("ad","")) for r in subjects}
    load={t.get("telefon",""):0 for t in teachers}
    rows=[]
    for c in classes:
        g=str(c.get("grade",""))
        for p in by_grade.get(g,[]):
            code=str(p.get("fen_kod","")); name=subj_name.get(code,code); hours=int(float(p.get("heftelik_saat","0") or 0))
            candidates=[t for t in teachers if name.lower() in [x.strip().lower() for x in re.split("[,;]",str(t.get("fenler","")))]]
            if not candidates: candidates=teachers
            if not candidates: continue
            t=min(candidates,key=lambda x:load.get(x.get("telefon",""),0))
            load[t.get("telefon","")]=load.get(t.get("telefon",""),0)+hours
            rows.append([c.get("ad",""),code,t.get("telefon",""),hours])
    return rows

def main():
    ap=argparse.ArgumentParser(description="Məktəb cədvəlini yaradır.")
    ap.add_argument("--ad", default="Məktəb", help="məktəb adı")
    ap.add_argument("--giris", default=str(SRC))
    ap.add_argument("--cixis", default=str(OUT))
    ap.add_argument("--qaydalar", default=str(QAYDALAR))
    ap.add_argument("--plan", default=str(PLAN))
    ap.add_argument("--mekteb-plan", default=str(ROOT/"Tədris_planları"/"mekteb_tedris_plani.csv"))
    ap.add_argument("--yeniden", action="store_true")
    ap.add_argument("--max-cehd", type=int, default=40)
    ap.add_argument("--iterasiya", type=int, default=50000)
    ap.add_argument("--limit", type=int, default=600000)
    a=ap.parse_args()
    giris=Path(a.giris); cixis=Path(a.cixis); hedef=cixis/slug(a.ad)
    if hedef.exists() and not a.yeniden: sys.exit(f"✗ {hedef} var; --yeniden verin")
    if hedef.exists(): shutil.rmtree(hedef)
    tmp=Path(tempfile.mkdtemp(prefix="cedvel_"))
    try:
        tables={}
        for f in ("03_fenler","04_muellimler","06_sinifler"):
            x=giris/f"{f}.xlsx"; c=giris/f"{f}.csv"
            if not x.exists() and not c.exists(): sys.exit(f"✗ {x} / {c} yoxdur")
            tables[f]=read_table(x if x.exists() else c)
        # otaqlar: yeni sxem (nömrə, mərtəbə, təyinat, tutum) və ya köhnə
        x=giris/"02_otaglar.xlsx"; c=giris/"02_otaglar.csv"
        if not x.exists() and not c.exists(): sys.exit("✗ 02_otaglar yoxdur")
        otaq=read_table(x if x.exists() else c)
        out=[]
        for r in otaq:
            num=r.get("otaq_nomresi",r.get("ad",""))
            out.append([num,room_type(r.get("teyinat",r.get("nov",""))),r.get("tutum",""),r.get("mertebe","")])
        write_rows(tmp/"02_otaglar.csv",["ad","nov","tutum","mertebe"],out)
        for f in ("03_fenler","04_muellimler","06_sinifler"):
            write_rows(tmp/f"{f}.csv",list(tables[f][0].keys()) if tables[f] else [],[[r.get(k,"") for k in (list(tables[f][0].keys()) if tables[f] else [])] for r in tables[f]])
        # 11: varsa oxu, yoxdursa plan+müəllimlərdən yarat
        x=giris/"11_sinif_fenleri.xlsx"; c=giris/"11_sinif_fenleri.csv"
        auto=False
        if x.exists() or c.exists():
            t11=read_table(x if x.exists() else c)
        else:
            auto=True
            plan=read_table(Path(a.plan))
            t11=auto_11(tables["06_sinifler"],tables["04_muellimler"],tables["03_fenler"],plan)
        rows11 = (t11 if auto else
                  [[r.get("sinif_ad",r.get("sinif","")),r.get("fen_kod",""),r.get("muellim_telefon",""),r.get("heftelik_saat","")] for r in t11])
        write_rows(tmp/"11_sinif_fenleri.csv",["sinif_ad","fen_kod","muellim_telefon","heftelik_saat"],rows11)
        cmd=[sys.executable,str(SOLVER),"--dir",str(tmp),"--qaydalar",a.qaydalar,"--yeniden",
             "--max-cehd",str(a.max_cehd),"--iterasiya",str(a.iterasiya),"--limit",str(a.limit)]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode!=0:
            print(r.stdout); print(r.stderr); sys.exit("✗ Cədvəl qurulmadı")
        hedef.mkdir(parents=True)
        shutil.copy(tmp/"ders-cedveli.xlsx", hedef/"Dərs_cədvəli.xlsx")
        shutil.copy(tmp/"12_ders_cedveli.csv", hedef/"Dərs_cədvəli.csv")
        shutil.copy(tmp/"cedvel_report.json", hedef/"hesabat.json")
        if auto: shutil.copy(tmp/"11_sinif_fenleri.csv", hedef/"11_sinif_fenleri.csv")
        mp=Path(a.mekteb_plan)
        if mp.exists():
            subprocess.run([sys.executable,str(ROOT/"Generator"/"plan_muqayise.py"),"--nazirlik",str(a.plan),"--mekteb",str(mp),"--cixis",str(hedef/"plan_muqayisesi.json")],capture_output=True)
        (hedef/"README.md").write_text(f"# {a.ad}\n\nTarix: {date.today():%Y-%m-%d}\n\n"
            "- `Dərs_cədvəli.xlsx` — məktəb formatı, hər sinif ayrı vərəq\n"
            "- `Dərs_cədvəli.csv` — maşın oxunaqlı\n"
            + ("- `11_sinif_fenleri.csv` — avtomatik təyin olunmuş müəllimlər\n" if auto else "")
            + "- `hesabat.json` — yoxlama\n",encoding="utf-8")
        print(f"✓ {hedef}"); print(f"✓ {hedef/'Dərs_cədvəli.xlsx'}")
    finally:
        shutil.rmtree(tmp,ignore_errors=True)
if __name__=="__main__": main()
