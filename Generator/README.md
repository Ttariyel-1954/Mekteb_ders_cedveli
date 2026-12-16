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
