#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
demo_yenile.py — brauzer tətbiqinin nümunə məlumatını yeniləyir.

Mənbələr:
    Gələn_EXSEL/Gələn_EXSEL-lər/03_fenler.xlsx
    Gələn_EXSEL/Gələn_EXSEL-lər/04_muellimler.xlsx
    Gələn_EXSEL/Gələn_EXSEL-lər/06_sinifler.xlsx
    Gələn_EXSEL/Gələn_EXSEL-lər/02_otaglar.xlsx
    Tədris_planları/nazirlik_tedris_plani_2026_2027.csv
    Gələn_EXSEL/Gələn_EXSEL-lər/13_mekteb_tedris_plani.xlsx

Nəticə: Generator/Cedvei_qurma.html içindəki `const DEMO = ...;` məlumatı
yenilənir. Sinif-fənn təyinatları Nazirliyin rəsmi planı əsasında, müəllimlərin
`fenler` sütununa uyğun olaraq, ən az yüklü müəllim seçilərək yaradılır.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
EXCEL = ROOT / "Gələn_EXSEL" / "Gələn_EXSEL-lər"
PLAN_CSV = ROOT / "Tədris_planları" / "nazirlik_tedris_plani_2026_2027.csv"
HTML = ROOT / "Generator" / "Cedvei_qurma.html"


def _text(value) -> str:
    if value is None:
        return ""
    return str(value).strip()


def read_xlsx(name: str) -> list[dict[str, str]]:
    wb = load_workbook(EXCEL / name, read_only=True, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    if not rows:
        return []
    header = [str(h).strip() for h in rows[0]]
    out = []
    for row in rows[1:]:
        if not any(cell is not None and str(cell).strip() for cell in row):
            continue
        out.append({key: _text(row[i] if i < len(row) else "") for i, key in enumerate(header)})
    return out


def read_plan() -> list[dict[str, str]]:
    with PLAN_CSV.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return [{k: _text(v) for k, v in row.items()} for row in rows]


def subject_codes(fenler: list[dict[str, str]]) -> dict[str, str]:
    return {row["kod"]: row["ad"] for row in fenler}


def make_assignments(
    sinifler: list[dict[str, str]],
    muellimler: list[dict[str, str]],
    plan: list[dict[str, str]],
    fenler: list[dict[str, str]],
) -> list[dict[str, str]]:
    """`autoAssign` ilə eyni məntiq: ən az ümumi yükü olan uyğun müəllim."""
    names = subject_codes(fenler)
    for t in muellimler:
        t["_subjects"] = {
            s.strip().lower()
            for s in re.split(r"[,;]", t.get("fenler", ""))
            if s.strip()
        }

    load: Counter[str] = Counter()
    rows: list[dict[str, str]] = []
    for cls in sinifler:
        grade = int(cls["grade"])
        for p in plan:
            if int(p["sinif"]) != grade:
                continue
            code = p["fen_kod"]
            subject_name = names.get(code, code).lower()
            qualified = [t for t in muellimler if subject_name in t["_subjects"]]
            pool = qualified or muellimler
            teacher = min(pool, key=lambda t: load[t["telefon"]])
            load[teacher["telefon"]] += int(p["heftelik_saat"] or 0)
            rows.append(
                {
                    "sinif_ad": cls["ad"],
                    "fen_kod": code,
                    "muellim_telefon": teacher["telefon"],
                    "heftelik_saat": p["heftelik_saat"],
                }
            )
    for t in muellimler:
        t.pop("_subjects", None)
    return rows


def main() -> None:
    fenler = read_xlsx("03_fenler.xlsx")
    muellimler = read_xlsx("04_muellimler.xlsx")
    sinifler = read_xlsx("06_sinifler.xlsx")
    otaglar = read_xlsx("02_otaglar.xlsx")
    plan = read_plan()
    mekteb_plan = read_xlsx("13_mekteb_tedris_plani.xlsx")

    sinif_fen = make_assignments(sinifler, muellimler, plan, fenler)
    total_lessons = sum(int(row["heftelik_saat"]) for row in sinif_fen)

    demo = {
        "sinif_fen": sinif_fen,
        "sinifler": sinifler,
        "muellimler": muellimler,
        "fenler": fenler,
        "otaglar": otaglar,
        "plan": plan,
        "mekteb_plan": mekteb_plan,
    }

    html = HTML.read_text(encoding="utf-8")
    marker = "const DEMO = "
    pos = html.index(marker) + len(marker)
    _, end = json.JSONDecoder().raw_decode(html[pos:])
    demo_json = json.dumps(demo, ensure_ascii=False, separators=(",", ":"))
    html = html[:pos] + demo_json + html[pos + end :]

    # Başlıqdakı canlı sinif/dərs sayını da nümunə ilə uyğunlaşdır.
    total_text = f"{total_lessons:,}".replace(",", " ")
    html = re.sub(
        r'<span class="badge">\d+ sinif · [\d ]+ dərs</span>',
        f'<span class="badge">{len(sinifler)} sinif · {total_text} dərs</span>',
        html,
        count=1,
    )
    HTML.write_text(html, encoding="utf-8")

    print(f"Nümunə yeniləndi: {len(sinifler)} sinif, {len(sinif_fen)} sinif-fənn, "
          f"{total_lessons} həftəlik saat, {len(muellimler)} müəllim, "
          f"{len(otaglar)} otaq.")
    print(f"Sinif-fənn sətirləri: {len(sinif_fen)}; plan sətirləri: {len(plan)}.")


if __name__ == "__main__":
    main()
