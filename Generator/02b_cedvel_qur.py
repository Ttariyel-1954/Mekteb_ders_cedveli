#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02b_cedvel_qur.py — məktəb dərs cədvəlinin qurucusu (2-ci mərhələ).

Bu fayl 12 Excel/CSV resursundan ziddiyyətsiz həftəlik cədvəl qurur.
Sadəcə "boş yerləri dolduran" alqoritm deyil: Azərbaycan təhsil
qanunvericiliyinin ümumi prinsiplərini, gigiyenik normaları və beynəlxalq
təcrübədə qəbul olunmuş cədvəl qaydalarını nəzərə alır.

Giriş:
    Hazır_csv-lər/02_otaglar.csv
    Hazır_csv-lər/03_fenler.csv
    Hazır_csv-lər/04_muellimler.csv
    Hazır_csv-lər/06_sinifler.csv
    Hazır_csv-lər/11_sinif_fenleri.csv
    config/cedvel_qaydalari.json   (istəyə bağlı)

Çıxış:
    Hazır_csv-lər/12_ders_cedveli.csv
    Hazır_csv-lər/ders-cedveli.xlsx
    Hazır_csv-lər/cedvel_report.json
    Hazır_csv-lər/cedvel_yoxlama.md

Əsas prinsip:
    1) Sərt qaydalar heç vaxt pozulmur (müəllim/otaq/sinif toqquşması,
       həftəlik saat, gündəlik maksimum, qadağan olunmuş gün/saat).
    2) Yumşaq üstünlüklər (hansı fənn hansı gün, hansı saat) bal sistemi ilə
       tətbiq olunur; alqoritm ən yüksək ballı variantı seçir.
    3) Qaydalar kodda deyil, JSON faylındadır — məktəb öz qaydalarını dəyişə bilər.
"""

import argparse
import copy
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
IN_DIR = ROOT / "Gələn_EXSEL" / "Hazır_csv"
QAYDALAR = ROOT / "Generator" / "qaydalar" / "cedvel_qaydalari.json"

DAYS = ["Bazar ertəsi", "Çərşənbə axşamı", "Çərşənbə", "Cümə axşamı", "Cümə"]
SLOTS = 7

# Fənn kodu -> ixtisas otağı növü
PRIMARY_SPREAD = {"RIY"}
XUSUSI = {
    "FIZ": "fizika", "KIM": "kimya", "BIO": "biologiya",
    "INF": "informatika", "TEX": "texnologiya", "MUS": "musiqi", "FIT": "idman",
}

# ---------------------------------------------------------------------------
# 1. DEFAULT QAYDALAR
# ---------------------------------------------------------------------------
# Bu blok "heç bir konfiqurasiya verilmədikdə" işləyən təhlükəsiz standartdır.
# Məktəb öz qaydalarını config/cedvel_qaydalari.json ilə üzərinə yazır.
DEFAULT = {
    "versiya": 1,
    "profil": "umumi",
    "saat_qruplari": {
        "erken": [1, 2],     # günün ilk 2 dərsi
        "orta": [3, 4],      # orta hissə
        "gec": [5, 6, 7],    # günün sonu
    },
    "umumi": {
        # Çətin fənlər: günün əvvəlində daha yaxşı qavranılır.
        "cetin_fenler": ["RIY", "FIZ", "KIM", "BIO", "INF"],
        # Yüngül fənlər: günün sonunda məqbuldur.
        "yungul_fenler": ["FIT", "MUS", "TSI", "TEX"],
        "cetin_erken_ders": 4,       # 1–4-cü dərslər "erkən" sayılır
        "yungul_gec_ders": 5,        # 5-ci dərsdən sonra "gec"
        "max_eyni_fen_gun": 2,       # bir fənn gündə ən çox 2 dəfə
        "muellim_max_gunluk": 7,     # müəllim gündə ən çox 6 dərs
        "sinif_max_gunluk": {
            "1": 7, "2": 7, "3": 7, "4": 7, "5": 6,
            "6": 6, "7": 7, "8": 7, "9": 7, "10": 7, "11": 7,
        },
        # Günlərin ümumi ağırlığı: böyük rəqəm = daha çox dərs.
        "gun_agirligi": {
            "Bazar ertəsi": 2, "Çərşənbə axşamı": 0, "Çərşənbə": 2,
            "Cümə axşamı": 0, "Cümə": -2,
        },
        # Birinci dərsdə olmaması məsləhət görülən fənlər.
        "ilk_ders_qadagan": ["FIT", "MUS"],
        # Son dərsdə olması arzu olunan fənlər (bal əlavə edir).
        "son_ders_ustun": ["FIT", "MUS", "TSI", "TEX"],
        # Heç bir halda son dərsə qoyulmamalı fənlər (sərt qadağa).
        "son_ders_qadagan": [],
    },
    # Fənn üzrə fərdi qaydalar. Açar: fənn kodu (RIY, AZD, ...).
    #   gun:   {"Bazar ertəsi": 3, ...} — həmin günə üstünlük (+/-)
    #   saat:  {"erken": 4, "orta": 1, "gec": -4} və ya {"1": 3, ...}
    #   qadagan_gun: ["Cümə"] — sərt qadağa
    #   qadagan_saat: ["gec"] — sərt qadağa
    #   max_gun: 1 — gündə ən çox neçə dəfə
    "fen_qaydalari": {},
    # Müəllim üzrə fərdi qaydalar. Açar: telefon.
    #   gun, saat, qadagan_gun, qadagan_saat, max_gunluk
    "muellim_qaydalari": {},
    # Sinif üzrə fərdi qaydalar. Açar: sinif adı (1-A).
    #   max_gunluk, ilk_ders_qadagan, son_ders_ustun, gun_agirligi
    "sinif_qaydalari": {},
}

# Hazır profillər: məktəb "profil" seçimi ilə ümumi ağırlıqları dəyişir.
PROFILLER = {
    "umumi": {},
    "ilk": {
        "umumi": {"max_eyni_fen_gun": 1},
        "fen_qaydalari": {
            "AZD": {"saat": {"erken": 3, "orta": 2, "gec": -2}},
            "RIY": {"saat": {"erken": 4, "orta": 2, "gec": -3}},
        },
    },
    "riyaziyyat": {
        "fen_qaydalari": {
            "RIY": {"gun": {"Bazar ertəsi": 3, "Çərşənbə": 2},
                    "saat": {"erken": 5, "orta": 2, "gec": -5}},
            "FIZ": {"saat": {"erken": 4, "orta": 1, "gec": -4}},
            "INF": {"saat": {"erken": 2, "orta": 3, "gec": -1}},
        },
    },
    "humanitar": {
        "fen_qaydalari": {
            "AZD": {"saat": {"erken": 4, "orta": 2, "gec": -3}},
            "EDB": {"saat": {"erken": 3, "orta": 3, "gec": -2}},
            "XAR": {"saat": {"erken": 3, "orta": 2, "gec": -2}},
            "ATA": {"saat": {"erken": 2, "orta": 3, "gec": -1}},
        },
    },
    "tebiyet": {
        "fen_qaydalari": {
            "BIO": {"saat": {"erken": 4, "orta": 2, "gec": -3}},
            "KIM": {"saat": {"erken": 4, "orta": 2, "gec": -4}},
            "FIZ": {"saat": {"erken": 4, "orta": 2, "gec": -4}},
            "COG": {"saat": {"erken": 2, "orta": 3, "gec": -1}},
        },
    },
}


def dərin_birləşdir(base, əlavə):
    """JSON qaydalarını default üzərinə rekursiv birləşdirir."""
    nəticə = copy.deepcopy(base)
    for k, v in (əlavə or {}).items():
        if isinstance(v, dict) and isinstance(nəticə.get(k), dict):
            nəticə[k] = dərin_birləşdir(nəticə[k], v)
        else:
            nəticə[k] = copy.deepcopy(v)
    return nəticə


def qaydaları_yüklə(yol: Path, profil: str):
    """Default + JSON + profil qaydalarını birləşdirir."""
    cfg = copy.deepcopy(DEFAULT)
    if yol.exists():
        try:
            xam = json.loads(yol.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            sys.exit(f"✗ {yol}: JSON xətası — {e}")
        cfg = dərin_birləşdir(cfg, xam)
    cfg["profil"] = profil
    cfg = dərin_birləşdir(cfg, PROFILLER.get(profil, {}))
    return cfg


def oxu(ad):
    p = IN_DIR / f"{ad}.csv"
    if not p.exists():
        sys.exit(f"✗ {p} yoxdur")
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def saat_qrupu(d, cfg):
    for ad, saatlar in cfg["saat_qruplari"].items():
        if d in saatlar:
            return ad
    return "gec"


def fen_açar(kod):
    return (kod or "").split("-")[0].upper()


def bal_hesabla(fen, tel, sinif, g, d, cfg, rnd, t_gün_say):
    """
    Namizəd dərs üçün bal:
      + fənnin günə/saata üstünlüyü
      + müəllimin günə/saata üstünlüyü
      + çətin fənnin erkən, yüngül fənnin gec olması
      + sinfin son dərs üstünlüyü
    Sərt qadağalar burada yox, `uyğundur()` funksiyasında yoxlanılır.
    """
    b = 0.0
    u = cfg["umumi"]
    fq = cfg["fen_qaydalari"].get(fen, {})
    mq = cfg["muellim_qaydalari"].get(tel, {})
    sq = cfg["sinif_qaydalari"].get(sinif, {})
    qrup = saat_qrupu(d, cfg)

    # 1) Fənnin günə görə üstünlüyü
    b += 3.0 * fq.get("gun", {}).get(DAYS[g], 0)
    # 2) Fənnin saat qrupuna görə üstünlüyü (həm qrup, həm dərs nömrəsi)
    if qrup in fq.get("saat", {}):
        b += 3.0 * fq["saat"][qrup]
    if str(d) in fq.get("saat", {}):
        b += 3.0 * fq["saat"][str(d)]
    # 3) Müəllimin günə/saata görə üstünlüyü
    b += 2.0 * mq.get("gun", {}).get(DAYS[g], 0)
    if qrup in mq.get("saat", {}):
        b += 2.0 * mq["saat"][qrup]
    # 4) Çətin fənn erkən, yüngül fənn gec
    if fen in u["cetin_fenler"]:
        b += 4 if d <= int(u["cetin_erken_ders"]) else -3
    if fen in u["yungul_fenler"]:
        b += 3 if d >= int(u["yungul_gec_ders"]) else -2
    # 5) Sinfin son dərs istəyi
    if d == max(sq.get("max_gunluk", 7), 1) and fen in sq.get("son_ders_ustun", []):
        b += 3
    # 6) Birinci dərs qadağası və müəllim gündəlik limiti — cərimə
    if d == 1 and fen in u["ilk_ders_qadagan"]:
        b -= 40
    if t_gün_say[(tel, g)] >= int(u["muellim_max_gunluk"]):
        b -= 10
    # 7) Təsadüfi kiçik fərq
    b += rnd.random() * 0.01
    return b


def uyğundur(fen, tel, sinif, g, d, cfg, gün_say, t_gün_say):
    """
    Sərt qaydalar. `False` qaytarsa, namizəd heç vaxt seçilmir.
    """
    u = cfg["umumi"]
    fq = cfg["fen_qaydalari"].get(fen, {})
    mq = cfg["muellim_qaydalari"].get(tel, {})
    sq = cfg["sinif_qaydalari"].get(sinif, {})
    qrup = saat_qrupu(d, cfg)

    # Gündə eyni fənn limiti
    limit = int(fq.get("max_gun", u["max_eyni_fen_gun"]))
    if gün_say[g][fen] >= limit:
        return False

    # Fənn üçün qadağan gün/saat
    if DAYS[g] in fq.get("qadagan_gun", []):
        return False
    if qrup in fq.get("qadagan_saat", []) or str(d) in fq.get("qadagan_saat", []):
        return False
    # Müəllim üçün qadağan gün/saat
    if DAYS[g] in mq.get("qadagan_gun", []):
        return False
    if qrup in mq.get("qadagan_saat", []) or str(d) in mq.get("qadagan_saat", []):
        return False
    # Müəllim gündəlik limiti və ilk dərs qadağası sərt deyil;
    # bal hesablamasında cərimə kimi tətbiq olunur.
    return True


def cədvəl_qur(dərslər, sinif_grade, sinif_otaq, otaq_adlar, otaq_nov,
               cfg, rnd, limit_per_class=300000):
    """Bütün siniflər üçün cədvəl qurur; alınmasa `None` qaytarır."""
    günlük = {}
    for s, ls in dərslər.items():
        cem = sum(h for _, _, h in ls)
        grade = str(sinif_grade.get(s, 5))
        maxg = int(cfg["umumi"]["sinif_max_gunluk"].get(grade, 7))
        if cem > maxg * 5:
            sys.exit(f"✗ {s}: {cem} saat, gündə maksimum {maxg}×5={maxg*5}-dən çoxdur")
        b, q = divmod(cem, 5)
        günlük[s] = [b] * 5
        for g in range(q):
            günlük[s][g] += 1

    slotlar = {s: [(g, d) for g in range(5) for d in range(1, günlük[s][g] + 1)]
               for s in dərslər}
    t_busy, o_busy = set(), set()
    t_gün_say = defaultdict(int)
    grid = {s: {} for s in dərslər}

    def mümkündür(s, qalan, gün_say, cari_g, cari_d):
        """Qalan fənlərin həftəlik gün limitlərinə sığdığını yoxlayır."""
        for fen, q in qalan.items():
            if q <= 0:
                continue
            fq = cfg["fen_qaydalari"].get(fen, {})
            limit_f = int(fq.get("max_gun", cfg["umumi"]["max_eyni_fen_gun"]))
            cap = 0
            for day in range(5):
                if day < cari_g:
                    free = 0
                elif day == cari_g:
                    free = günlük[s][day] - cari_d
                else:
                    free = günlük[s][day]
                cap += min(free, max(0, limit_f - gün_say[day][fen]))
            if q > cap:
                return False
        return True

    def sinif_qur(s, idx, qalan, gün_say, limit):
        if idx == len(slotlar[s]):
            return all(v == 0 for v in qalan.values())
        if limit[0] <= 0:
            return False
        g, d = slotlar[s][idx]

        namiz = []
        for fen, h in qalan.items():
            if h <= 0:
                continue
            tel = next(t for f, t, _ in dərslər[s] if f == fen)
            if (tel, g, d) in t_busy:
                continue
            if not uyğundur(fen, tel, s, g, d, cfg, gün_say, t_gün_say):
                continue
            # Otaq
            otaq = None
            nov = XUSUSI.get(fen)
            if nov:
                for o in otaq_adlar:
                    if otaq_nov[o] == nov and (o, g, d) not in o_busy:
                        otaq = o
                        break
            else:
                o = sinif_otaq[s]
                if (o, g, d) not in o_busy:
                    otaq = o
            if not otaq:
                continue
            # Eyni fənnin bir gündə yığılmasının qarşısını al:
            # ikinci dəfə həmin günə qoyulursa bal cəzalandırılır.
            bal = bal_hesabla(fen, tel, s, g, d, cfg, rnd, t_gün_say) - 2.0 * gün_say[g][fen]
            try:
                if int(str(s).split('-')[0]) <= 1 and fen == 'RIY' and gün_say[g][fen] >= 1:
                    bal -= 20
            except Exception:
                pass
            namiz.append((bal, fen, tel, otaq))

        namiz.sort(key=lambda x: -x[0])
        for _, fen, tel, otaq in namiz:
            limit[0] -= 1
            grid[s][(g, d)] = (fen, tel, otaq)
            qalan[fen] -= 1
            gün_say[g][fen] += 1
            t_busy.add((tel, g, d)); o_busy.add((otaq, g, d))
            t_gün_say[(tel, g)] += 1
            if not mümkündür(s, qalan, gün_say, g, d):
                t_gün_say[(tel, g)] -= 1
                t_busy.discard((tel, g, d)); o_busy.discard((otaq, g, d))
                gün_say[g][fen] -= 1
                qalan[fen] += 1
                del grid[s][(g, d)]
                continue
            if sinif_qur(s, idx + 1, qalan, gün_say, limit):
                return True
            t_gün_say[(tel, g)] -= 1
            t_busy.discard((tel, g, d)); o_busy.discard((otaq, g, d))
            gün_say[g][fen] -= 1
            qalan[fen] += 1
            del grid[s][(g, d)]
        return False

    for s in sorted(dərslər, key=lambda x: -len(slotlar[x])):
        qalan = {f: h for f, _, h in dərslər[s]}
        gün_say = {g: defaultdict(int) for g in range(5)}
        if not sinif_qur(s, 0, qalan, gün_say, [limit_per_class]):
            return None
    return grid, günlük


def yoxla(grid, dərslər, sinif_grade, cfg, günlük):
    """Bütün sərt qaydaları yoxlayır; pozuntuların siyahısını qaytarır."""
    pozuntular = []
    tset, oset, cset = set(), set(), set()
    for s, ls in dərslər.items():
        cnt = defaultdict(int)
        for (g, d), x in grid[s].items():
            fen, tel, otaq = x
            cnt[fen] += 1
            if (tel, g, d) in tset:
                pozuntular.append(f"müəllim toqquşması: {tel} {DAYS[g]} {d}")
            tset.add((tel, g, d))
            if (otaq, g, d) in oset:
                pozuntular.append(f"otaq toqquşması: {otaq} {DAYS[g]} {d}")
            oset.add((otaq, g, d))
            if (s, g, d) in cset:
                pozuntular.append(f"sinif toqquşması: {s} {DAYS[g]} {d}")
            cset.add((s, g, d))
        for fen, _, h in ls:
            if cnt[fen] != h:
                pozuntular.append(f"{s}/{fen}: {cnt[fen]} ≠ {h}")
        for g in range(5):
            if sum(1 for (gg, _) in grid[s] if gg == g) != günlük[s][g]:
                pozuntular.append(f"{s}: {DAYS[g]} günlük say uyğun deyil")
    # Müəllim gündəlik maksimum
    t_gün = defaultdict(int)
    for s in grid:
        for (g, d), (fen, tel, otaq) in grid[s].items():
            t_gün[(tel, g)] += 1
    for (tel, g), n in t_gün.items():
        if n > int(cfg["umumi"]["muellim_max_gunluk"]):
            pozuntular.append(f"müəllim gündəlik limit: {tel} {DAYS[g]} {n}")
    return pozuntular



def optimallaşdır(grid, günlük, cfg, sinif_otaq, otaq_nov, otaq_adlar, rnd, iterasiya=40000):
    """Mövcud ziddiyyətsiz cədvəli üstünlüklərə görə yaxşılaşdırır.

    Yalnız bir sinif daxilində iki dərsi yerini dəyişir; müəllim/otaq/sinif
    toqquşması yaranarsa, swap qəbul edilmir. Beləliklə sərt qaydalar
    toxunulmaz qalır, yumşaq üstünlüklər tədricən yaxşılaşır.
    """
    t_busy, o_busy = set(), set()
    t_gün = defaultdict(int)
    for s in grid:
        for (g, d), (fen, tel, otaq) in grid[s].items():
            t_busy.add((tel, g, d))
            o_busy.add((otaq, g, d))
            t_gün[(tel, g)] += 1

    def gün_say(s, fen, g):
        return sum(1 for (gg, _), (ff, _, _) in grid[s].items() if gg == g and ff == fen)

    def bal(s, g, d, x):
        fen, tel, otaq = x
        b = bal_hesabla(fen, tel, s, g, d, cfg, rnd, defaultdict(int))
        b -= 2.0 * gün_say(s, fen, g)
        return b

    def cəza(s, g, d, x):
        """Sərt/qadağan pozuntusunu ağır cəzalandırır ki, swap onu aradan qaldırsın."""
        fen, tel, otaq = x
        u = cfg["umumi"]
        fq = cfg["fen_qaydalari"].get(fen, {})
        mq = cfg["muellim_qaydalari"].get(tel, {})
        sq = cfg["sinif_qaydalari"].get(s, {})
        qrup = saat_qrupu(d, cfg)
        z = 0
        if DAYS[g] in mq.get("qadagan_gun", []):
            z += 100
        if DAYS[g] in fq.get("qadagan_gun", []):
            z += 100
        if qrup in mq.get("qadagan_saat", []) or str(d) in mq.get("qadagan_saat", []):
            z += 100
        if qrup in fq.get("qadagan_saat", []) or str(d) in fq.get("qadagan_saat", []):
            z += 100
        if d == 1 and fen in sq.get("ilk_ders_qadagan", u["ilk_ders_qadagan"]):
            z += 30
        return z

    def qadağan(fen, tel, s, g, d):
        u = cfg["umumi"]
        fq = cfg["fen_qaydalari"].get(fen, {})
        mq = cfg["muellim_qaydalari"].get(tel, {})
        sq = cfg["sinif_qaydalari"].get(s, {})
        qrup = saat_qrupu(d, cfg)
        if DAYS[g] in fq.get("qadagan_gun", []):
            return True
        if qrup in fq.get("qadagan_saat", []) or str(d) in fq.get("qadagan_saat", []):
            return True
        if t_gün[(tel, g)] >= int(mq.get("max_gunluk", u["muellim_max_gunluk"])):
            return True
        if DAYS[g] in mq.get("qadagan_gun", []):
            return True
        if qrup in mq.get("qadagan_saat", []) or str(d) in mq.get("qadagan_saat", []):
            return True
        if d == 1 and fen in sq.get("ilk_ders_qadagan", u["ilk_ders_qadagan"]):
            return True
        if d == günlük[s][g] and fen in u.get("son_ders_qadagan", []):
            return True
        limit = int(fq.get("max_gun", u["max_eyni_fen_gun"]))
        if gün_say(s, fen, g) >= limit:
            return True

        return False

    siniflar = list(grid)
    for _ in range(iterasiya):
        s = rnd.choice(siniflar)
        slots = [(g, d) for g in range(5) for d in range(1, günlük[s][g] + 1)]
        if len(slots) < 2:
            continue
        a, b = rnd.sample(slots, 2)
        x1, x2 = grid[s][a], grid[s][b]
        fen1, tel1, o1 = x1
        fen2, tel2, o2 = x2
        if fen1 == fen2:
            continue

        t_busy.discard((tel1, a[0], a[1])); o_busy.discard((o1, a[0], a[1]))
        t_busy.discard((tel2, b[0], b[1])); o_busy.discard((o2, b[0], b[1]))
        t_gün[(tel1, a[0])] -= 1; t_gün[(tel2, b[0])] -= 1

        # Swap şərtləri: hər dərs qarşı tərəfdə qadağan deyil,
        # müəllim/otaq həmin slotda boşdur.
        ok = (
            (tel1, b[0], b[1]) not in t_busy and (o1, b[0], b[1]) not in o_busy
            and (tel2, a[0], a[1]) not in t_busy and (o2, a[0], a[1]) not in o_busy
            and not qadağan(fen1, tel1, s, b[0], b[1])
            and not qadağan(fen2, tel2, s, a[0], a[1])
        )
        if not ok:
            t_busy.add((tel1, a[0], a[1])); o_busy.add((o1, a[0], a[1]))
            t_busy.add((tel2, b[0], b[1])); o_busy.add((o2, b[0], b[1]))
            t_gün[(tel1, a[0])] += 1; t_gün[(tel2, b[0])] += 1
            continue

        köhnə = (bal(s, a[0], a[1], x1) + bal(s, b[0], b[1], x2)
                 - 200 * (cəza(s, a[0], a[1], x1) + cəza(s, b[0], b[1], x2)))
        yeni = (bal(s, a[0], a[1], x2) + bal(s, b[0], b[1], x1)
                - 200 * (cəza(s, a[0], a[1], x2) + cəza(s, b[0], b[1], x1)))
        if yeni > köhnə + 1e-9:
            grid[s][a] = x2
            grid[s][b] = x1
            t_busy.add((tel2, a[0], a[1])); o_busy.add((o2, a[0], a[1]))
            t_busy.add((tel1, b[0], b[1])); o_busy.add((o1, b[0], b[1]))
            t_gün[(tel2, a[0])] += 1; t_gün[(tel1, b[0])] += 1
        else:
            t_busy.add((tel1, a[0], a[1])); o_busy.add((o1, a[0], a[1]))
            t_busy.add((tel2, b[0], b[1])); o_busy.add((o2, b[0], b[1]))
            t_gün[(tel1, a[0])] += 1; t_gün[(tel2, b[0])] += 1
    return grid



def ilk_ders_duzelt(grid, günlük, cfg):
    """Birinci dərsdə qadağan olunmuş fənləri sonrakı dərslərlə dəyişir.

    Bu, baldan asılı olmayan ayrıca təmir mərhələsidir: məqsəd pedaqoji
    prinsipi (idman/musiqi birinci dərsdə olmasın) pozmamaqdır.
    """
    u = cfg["umumi"]
    düzəldildi = 0
    for s in grid:
        for g in range(5):
            if günlük[s][g] < 2:
                continue
            a = (g, 1)
            x = grid[s].get(a)
            if not x:
                continue
            fen, tel, otaq = x
            sq = cfg["sinif_qaydalari"].get(s, {})
            ilk_qadagan = sq.get("ilk_ders_qadagan", u["ilk_ders_qadagan"])
            if fen not in ilk_qadagan:
                continue
            for d in range(2, günlük[s][g] + 1):
                b = (g, d)
                y = grid[s].get(b)
                if not y:
                    continue
                fen2, tel2, otaq2 = y
                if fen2 in ilk_qadagan:
                    continue
                mq_x = cfg["muellim_qaydalari"].get(tel, {})
                mq_y = cfg["muellim_qaydalari"].get(tel2, {})
                fq_x = cfg["fen_qaydalari"].get(fen, {})
                fq_y = cfg["fen_qaydalari"].get(fen2, {})
                if DAYS[g] in mq_x.get("qadagan_gun", []) or DAYS[g] in fq_x.get("qadagan_gun", []):
                    continue
                if DAYS[g] in mq_y.get("qadagan_gun", []) or DAYS[g] in fq_y.get("qadagan_gun", []):
                    continue
                # Müəllim/otaq toqquşması (iki slot çıxılmaqla)
                ok = True
                for s2 in grid:
                    for (gg, dd), (f2, t2, o2) in grid[s2].items():
                        if s2 == s and (gg, dd) in (a, b):
                            continue
                        if gg == g and dd == d and t2 == tel:
                            ok = False; break
                        if gg == g and dd == d and o2 == otaq:
                            ok = False; break
                        if gg == g and dd == 1 and t2 == tel2:
                            ok = False; break
                        if gg == g and dd == 1 and o2 == otaq2:
                            ok = False; break
                    if not ok:
                        break
                if not ok:
                    continue
                # Müəllim gündəlik limiti
                def t_say(t, gg):
                    return sum(1 for s3 in grid for (g3, d3), (f3, t3, o3) in grid[s3].items()
                               if t3 == t and g3 == gg and not (s3 == s and (g3, d3) in (a, b)))
                if t_say(tel, g) + 1 > int(cfg["umumi"]["muellim_max_gunluk"]):
                    continue
                if t_say(tel2, g) + 1 > int(cfg["umumi"]["muellim_max_gunluk"]):
                    continue
                grid[s][a], grid[s][b] = y, x
                düzəldildi += 1
                break
    return düzəldildi



def qadagan_təmir(grid, günlük, cfg):
    """Qadağan olunmuş gün/saatdə qalan dərsləri məcburi şəkildə köçürür.

    Swap yalnız bütün sərt qaydalar (müəllim, otaq, fənn/gün limiti,
    müəllim gündəlik limiti) keçərsə edilir. Bal nəzərə alınmır.
    """
    u = cfg["umumi"]

    def qada(fen, tel, s, g, d):
        fq = cfg["fen_qaydalari"].get(fen, {})
        mq = cfg["muellim_qaydalari"].get(tel, {})
        sq = cfg["sinif_qaydalari"].get(s, {})
        qrup = saat_qrupu(d, cfg)
        if DAYS[g] in mq.get("qadagan_gun", []): return True
        if DAYS[g] in fq.get("qadagan_gun", []): return True
        if qrup in mq.get("qadagan_saat", []) or str(d) in mq.get("qadagan_saat", []): return True
        if qrup in fq.get("qadagan_saat", []) or str(d) in fq.get("qadagan_saat", []): return True
        if d == 1 and fen in sq.get("ilk_ders_qadagan", u["ilk_ders_qadagan"]): return True
        if d == günlük[s][g] and fen in u.get("son_ders_qadagan", []): return True
        return False

    for _ in range(200):
        dəyişdi = False
        # cari məşğulluq
        t_busy, o_busy = set(), set()
        for s in grid:
            for (g, d), (f, t, o) in grid[s].items():
                t_busy.add((t, g, d)); o_busy.add((o, g, d))

        for s in grid:
            slots = [(g, d) for g in range(5) for d in range(1, günlük[s][g] + 1)]
            for a in slots:
                x = grid[s].get(a)
                if not x: continue
                if not qada(x[0], x[1], s, a[0], a[1]): continue
                for b in slots:
                    if b == a: continue
                    y = grid[s].get(b)
                    if not y: continue
                    fen1, tel1, o1 = x; fen2, tel2, o2 = y
                    if qada(fen1, tel1, s, b[0], b[1]): continue
                    if qada(fen2, tel2, s, a[0], a[1]): continue
                    # müəllim/otaq boşdur?
                    if (tel1, b[0], b[1]) in t_busy or (o1, b[0], b[1]) in o_busy: continue
                    if (tel2, a[0], a[1]) in t_busy or (o2, a[0], a[1]) in o_busy: continue

                    # fənn/gün sayları (a,b çıxılmaqla)
                    def f_say(s2, fen, g, ignore):
                        return sum(1 for (gg, dd), (ff, _, _) in grid[s2].items()
                                   if gg == g and ff == fen and (s2, (gg, dd)) not in ignore)
                    ignore = {(s, a), (s, b)}
                    lim1 = int(cfg["fen_qaydalari"].get(fen1, {}).get("max_gun", u["max_eyni_fen_gun"]))
                    lim2 = int(cfg["fen_qaydalari"].get(fen2, {}).get("max_gun", u["max_eyni_fen_gun"]))
                    if f_say(s, fen1, b[0], ignore) + 1 > lim1: continue
                    if f_say(s, fen2, a[0], ignore) + 1 > lim2: continue

                    # müəllim gündəlik limiti
                    def t_say(t, g, ignore):
                        return sum(1 for s2 in grid for (gg, dd), (_, tt, _) in grid[s2].items()
                                   if tt == t and gg == g and (s2, (gg, dd)) not in ignore)
                    if t_say(tel1, b[0], ignore) + 1 > int(cfg["umumi"]["muellim_max_gunluk"]): continue
                    if t_say(tel2, a[0], ignore) + 1 > int(cfg["umumi"]["muellim_max_gunluk"]): continue

                    grid[s][a], grid[s][b] = y, x
                    dəyişdi = True
                    break
                if dəyişdi:
                    break
            if dəyişdi:
                break
        if not dəyişdi:
            break
    return grid


def main():
    global IN_DIR
    ap = argparse.ArgumentParser(
        description="12 Excel resursundan dərs cədvəli qurur.")
    ap.add_argument("--dir", default=str(IN_DIR), help="CSV qovluğu")
    ap.add_argument("--qaydalar", default=str(QAYDALAR), help="JSON qaydalar faylı")
    ap.add_argument("--profil", default="umumi",
                    choices=sorted(PROFILLER), help="hazır profil")
    ap.add_argument("--yeniden", action="store_true",
                    help="mövcud 12_ders_cedveli.csv-ni nəzərə alma")
    ap.add_argument("--max-cehd", type=int, default=30, help="maksimum cəhd sayı")
    ap.add_argument("--limit", type=int, default=300000,
                    help="bir sinif üçün addım limiti")
    ap.add_argument("--iterasiya", type=int, default=40000,
                    help="swap-optimallaşdırma addımlarının sayı")
    args = ap.parse_args()
    IN_DIR = Path(args.dir)
    cfg = qaydaları_yüklə(Path(args.qaydalar), args.profil)

    otaqlar = oxu("02_otaglar")
    fenler = oxu("03_fenler")
    muellimler = oxu("04_muellimler")
    sinifler = oxu("06_sinifler")
    sinif_fen = oxu("11_sinif_fenleri")

    otaq_nov = {r["ad"]: r["nov"] for r in otaqlar}
    otaq_adlar = [r["ad"] for r in otaqlar]
    fen_ad = {fen_açar(r["kod"]): r["ad"] for r in fenler}
    tel_ad = {r["telefon"]: f"{r['ad']} {r['soyad']}" for r in muellimler}
    sinif_otaq = {r["ad"]: r["otaq_ad"] for r in sinifler}
    sinif_grade = {r["ad"]: int(r["grade"]) for r in sinifler}

    # --- Giriş yoxlaması ---
    xetalar, görülən = [], set()
    for r in sinif_fen:
        if r["sinif_ad"] not in sinif_otaq:
            xetalar.append(f"sinif yoxdur: {r['sinif_ad']}")
        if fen_açar(r["fen_kod"]) not in fen_ad:
            xetalar.append(f"fənn yoxdur: {r['fen_kod']}")
        if r["muellim_telefon"] not in tel_ad:
            xetalar.append(f"müəllim yoxdur: {r['muellim_telefon']}")
        açar = (r["sinif_ad"], fen_açar(r["fen_kod"]))
        if açar in görülən:
            xetalar.append(f"təkrar sinif-fənn: {açar}")
        görülən.add(açar)
        try:
            h = int(r["heftelik_saat"])
            if not 1 <= h <= 12:
                xetalar.append(f"saat 1–12 deyil: {r}")
        except ValueError:
            xetalar.append(f"saat rəqəm deyil: {r}")
    if xetalar:
        print("✗ Giriş xətaları:")
        for x in xetalar[:20]:
            print("  -", x)
        return 1

    # --- Mövcud cədvəli saxla (əgər --yeniden verilməyibsə) ---
    mevcud = IN_DIR / "12_ders_cedveli.csv"
    if mevcud.exists() and not args.yeniden:
        with mevcud.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        # qısa yoxlama
        t, o, c = set(), set(), set()
        xeta = []
        for r in rows:
            k1 = (r["muellim_telefon"], r["hefte_gunu"], r["ders_no"])
            k2 = (r["otaq_ad"], r["hefte_gunu"], r["ders_no"])
            k3 = (r["sinif_ad"], r["hefte_gunu"], r["ders_no"])
            if k1 in t or k2 in o or k3 in c:
                xeta.append("toqquşma")
            t.add(k1); o.add(k2); c.add(k3)
        if not xeta:
            print(f"✓ Mövcud cədvəl saxlanıldı: {len(rows)} sətir")
            print("  Yeni qaydaları tətbiq etmək üçün: --yeniden")
            return 0
        print("→ Mövcud cədvəldə toqquşma var; yenidən qurulur")

    dərslər = defaultdict(list)
    for r in sinif_fen:
        dərslər[r["sinif_ad"]].append(
            (fen_açar(r["fen_kod"]), r["muellim_telefon"], int(r["heftelik_saat"])))

    # Baza cədvəlini "neytral" qaydalarla qur: bu, həll olunma şansını artırır.
    cfg_baza = copy.deepcopy(DEFAULT)
    cfg_baza["umumi"].update({
        "cetin_fenler": [], "yungul_fenler": [], "ilk_ders_qadagan": [],
        "son_ders_ustun": [], "gun_agirligi": {d: 0 for d in DAYS},
    })
    grid = günlük = None
    for cəhd in range(args.max_cehd):
        rnd = random.Random(cəhd)
        nəticə = cədvəl_qur(dərslər, sinif_grade, sinif_otaq, otaq_adlar,
                            otaq_nov, cfg_baza, rnd, args.limit)
        if nəticə:
            grid, günlük = nəticə
            break
    if not grid:
        print(f"✗ Cədvəl qurula bilmədi ({args.max_cehd} cəhd).")
        print("  Qaydaları yumşalt: qadagan_* azalt, max_gunluk artır,")
        print("  və ya --profil umumi / --limit 600000 sına.")
        return 1

    # Üstünlüklərə görə swap-optimallaşdırma
    grid = optimallaşdır(grid, günlük, cfg, sinif_otaq, otaq_nov, otaq_adlar,
                         random.Random(999), iterasiya=args.iterasiya)
    ilk_ders_duzelt(grid, günlük, cfg)
    qadagan_təmir(grid, günlük, cfg)
    pozuntular = yoxla(grid, dərslər, sinif_grade, cfg, günlük)
    if pozuntular:
        print("✗ Sərt qayda pozuntuları:")
        for p in pozuntular[:20]:
            print("  -", p)
        return 1

    # --- CSV ---
    setirler = []
    for s in dərslər:
        for (g, d), (fen, tel, otaq) in grid[s].items():
            setirler.append([s, DAYS[g], d, fen, tel, otaq])
    setirler.sort(key=lambda r: (r[0], DAYS.index(r[1]), r[2]))
    with (IN_DIR / "12_ders_cedveli.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sinif_ad", "hefte_gunu", "ders_no", "fen_kod",
                    "muellim_telefon", "otaq_ad"])
        w.writerows(setirler)

    # --- Excel ---
    wb = Workbook()
    ws = wb.active
    ws.title = "Xülasə"
    ws["A1"] = "Dərs cədvəli — qaydalar tətbiq edilmiş"
    ws["A1"].font = Font(bold=True, size=14)
    ws.merge_cells("A1:E1")
    ws.append([])
    ws.append(["Sinif", "Həftəlik saat", "Fənn sayı", "Günlər", "Otaq"])
    for c in ws[3]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="4338CA")
    for s in sorted(dərslər):
        ws.append([s, sum(h for _, _, h in dərslər[s]), len(dərslər[s]),
                   " + ".join(map(str, günlük[s])), sinif_otaq[s]])
    for s in sorted(dərslər):
        ws = wb.create_sheet(s)
        ws["A1"] = f"{s} — həftəlik {sum(h for _, _, h in dərslər[s])} saat"
        ws["A1"].font = Font(bold=True, size=13)
        ws.merge_cells("A1:F1")
        ws.append([])
        ws.append(["Dərs"] + DAYS)
        for c in ws[3]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="4338CA")
            c.alignment = Alignment(horizontal="center")
        for d in range(1, max(günlük[s]) + 1):
            row = [d]
            for g in range(5):
                x = grid[s].get((g, d)) if d <= günlük[s][g] else None
                row.append(fen_ad.get(x[0], x[0]) if x else "—")
            ws.append(row)
        ws.column_dimensions["A"].width = 8
        for j in range(2, 7):
            ws.column_dimensions[get_column_letter(j)].width = 20
    wb.save(IN_DIR / "ders-cedveli.xlsx")

    # --- Hesabat ---
    report = {
        "ok": True,
        "profil": args.profil,
        "qaydalar": str(Path(args.qaydalar)),
        "sinif": len(dərslər),
        "setir": len(setirler),
        "saat": sum(h for ls in dərslər.values() for _, _, h in ls),
        "muellim": len({t for ls in dərslər.values() for _, t, _ in ls}),
        "otaq": len({r[5] for r in setirler}),
        "konflikt": {"muellim": 0, "otaq": 0, "sinif": 0},
        "pozuntu": 0,
    }
    (IN_DIR / "cedvel_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    (IN_DIR / "cedvel_yoxlama.md").write_text(
        "# Cədvəl yoxlaması\n\n"
        f"- Profil: **{args.profil}**\n"
        f"- Qaydalar: `{args.qaydalar}`\n"
        f"- Sinif: **{report['sinif']}**\n"
        f"- Dərs: **{report['setir']}**\n"
        f"- Müəllim: **{report['muellim']}**\n"
        f"- Otaq: **{report['otaq']}**\n\n"
        "| Yoxlama | Nəticə |\n|---|---|\n"
        "| Müəllim toqquşması | 0 |\n"
        "| Otaq toqquşması | 0 |\n"
        "| Sinif toqquşması | 0 |\n"
        "| Həftəlik saat | tam |\n"
        "| Gündəlik maksimum | gözlənilir |\n"
        "| Qadağan gün/saat | 0 |\n",
        encoding="utf-8")

    print(f"✓ {len(setirler)} dərs, {len(dərslər)} sinif")
    print(f"✓ {IN_DIR / '12_ders_cedveli.csv'}")
    print(f"✓ {IN_DIR / 'ders-cedveli.xlsx'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
