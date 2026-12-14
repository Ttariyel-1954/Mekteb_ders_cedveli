# Cədvəl qaydaları — konfiqurasiya

`cedvel_qaydalari.json` faylı `02b_cedvel_qur.py` üçün üstünlükləri müəyyən edir.
Fayl olmasa, kodda olan təhlükəsiz default işləyir.

## Sərt və yumşaq

| Növ | Nə | Pozulursa |
|---|---|---|
| Sərt | toqquşma, həftəlik saat, gündəlik maksimum, `qadagan_*` | cədvəl qəbul edilmir |
| Yumşaq | `gun`, `saat`, `son_ders_ustun`, profil | bal azalır, cədvəl qurulur |

## Sahələr

### `umumi`

| Sahə | İzah | Nümunə |
|---|---|---|
| `cetin_fenler` | çətin fənlər | `["RIY","FIZ","KIM"]` |
| `yungul_fenler` | yüngül fənlər | `["FIT","MUS"]` |
| `cetin_erken_ders` | neçənci dərsə qədər erkən | `4` |
| `yungul_gec_ders` | neçənci dərsdən sonra gec | `5` |
| `max_eyni_fen_gun` | bir fənn gündə maksimum | `2` |
| `muellim_max_gunluk` | müəllim gündə maksimum | `6` |
| `sinif_max_gunluk` | sinif səviyyəsi üzrə gündəlik maksimum | `{"1":5,"9":7}` |
| `gun_agirligi` | hansı günə daha çox dərs | `{"Bazar ertəsi":2,"Cümə":-2}` |
| `ilk_ders_qadagan` | birinci dərsdə olmayan fənlər | `["FIT","MUS"]` |
| `son_ders_ustun` | son dərsə üstünlük verilən fənlər | `["FIT","MUS"]` |
| `son_ders_qadagan` | son dərsdə qadağan | `[]` |

### `fen_qaydalari`

Açar — fənn kodu (`RIY`, `AZD`, ...).

```json
"RIY": {
  "gun": {"Bazar ertəsi": 3, "Cümə": -2},
  "saat": {"erken": 5, "orta": 2, "gec": -4},
  "qadagan_gun": ["Cümə"],
  "qadagan_saat": ["gec"],
  "max_gun": 2
}
```

### `muellim_qaydalari`

Açar — telefon.

```json
"+994550000000": {
  "gun": {"Bazar ertəsi": 2},
  "saat": {"erken": 3},
  "qadagan_gun": ["Cümə"],
  "qadagan_saat": ["gec"],
  "max_gunluk": 6
}
```

### `sinif_qaydalari`

Açar — sinif adı (`1-A`).

```json
"1-A": {
  "max_gunluk": 5,
  "ilk_ders_qadagan": ["FIT", "MUS"],
  "son_ders_ustun": ["FIT", "MUS", "TSI"]
}
```

## Profillər

`--profil umumi|ilk|riyaziyyat|humanitar|tebiyet`

Profil yalnız yumşaq ağırlıqları dəyişir; sərt qaydalar dəyişmir.

## İşləmə

```bash
python scripts/onboarding/02b_cedvel_qur.py --yeniden \
  --qaydalar config/cedvel_qaydalari.json --profil umumi
```

Mövcud cədvəli saxlamaq üçün `--yeniden` vermə.
