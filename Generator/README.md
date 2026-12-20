# Generator qovluğu

| Fayl | Nə |
|---|---|
| `Cedvei_qurma.html` | Əsas interfeys — tətbiqin bütün işi buradadır |
| `Cedveller.html` | Açılış səhifəsi |
| `index.html` | `Cedvei_qurma.html`-ə yönləndirir |
| `02b_cedvel_qur.py` | Cədvəl alqoritmi (Python) |
| `cedvel_yarat.py` | Excel fayllarından `Hazır_cədvəl`-ə yazır |
| `plan_muqayise.py` | Nazirlik planı ilə məktəb planını müqayisə edir |
| `demo_yenile.py` | Rəsmi plan və Excel fayllarından brauzerdəki nümunə məlumatı yeniləyir |
| `qaydalar/cedvel_qaydalari.json` | Ümumi cədvəl qaydaları |

Brauzer nüvəsi `Cedvei_qurma.html` içindədir. Cədvəl qurucusu üç mərhələdə
işləyir: sərbəst sinif cədvəli, min-conflicts tənzimləməsi və yumşaq
keyfiyyətin yaxşılaşdırılması. “Müəllimlər fənn üzrə”, “Otaqlar” və
“Dərs vaxtları diaqramı” bölmələri də həmin fayldadır.

Nümunə məlumatını yeniləmək:

```bash
python3 Generator/demo_yenile.py
```

Nümunədə 2 kimya, 2 fizika, 1 biologiya və 1 h/h otağı var. Rəsmi plan üzrə
biologiya üçün 44 həftəlik saat tələb olunur; tətbiqin fallback rejimi default
aktiv olduğundan nümunədə nəzəri minimum 9; solver 11 biologiya dərsi adi sinifdə göstərir.
Sərt rejim üçün fallback seçimini söndürün; o zaman ikinci biologiya otağı
lazımdır. I–IV sinifləri öz otaqlarına bağlıdır, V–XI sinifləri üçün otaq
dinamik seçilir.

Açmaq:

```bash
open Generator/Cedvei_qurma.html        # macOS
start Generator\Cedvei_qurma.html       # Windows
```

## Preflight yoxlamaları (2026-12-20)

Cədvəl axtarışı başlamazdan əvvəl sürətli uyğunluq yoxlamaları aparılır:

- eyni müəllimləri paylaşan fənn qruplarında tələb tutumdan çoxdursa,
  `Müəllim qrupu` xətası dərhal göstərilir;
- hər müəllimin həftəlik yükü gündəlik maksimumu ilə mümkün gün sayının hasilindən
  çoxdursa, gün bağlılığı olmasa da `Müəllim günü` xətası göstərilir;
- sinif–fənn üzrə həftəlik saat, gün bağlılığından asılı olmayaraq,
  `5 × gündəlik maksimum` həddinə sığmırsa, `Fənn günü` xətası verilir;
- “Müəllim gündəlik maksimum” dəyişəndə bütün müəllimlərin fərdi gündəlik
  maksimumu yenilənir; yalnız bundan sonra fərdi sahədə fərqli dəyər seçmək olar.

Nümunə yoxlama: `Cedvei_qurma.html?demo=1` açılır, `Bir fənn gündə maksimum`
1 edilərsə `Fənn günü`, `Müəllim gündəlik maksimum` 1 edilərsə `Müəllim qrupu`
izahı görünməlidir. Default nümunə (6/2) 40 sinif, 1131 dərs və 0 toqquşma ilə
nəticə verir.
