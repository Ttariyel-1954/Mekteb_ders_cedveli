# Tədris planları

- `Nazirlik_2026-2027_tedris_planlari.pdf` — Nazirliyin rəsmi əmrinin
  **2 nömrəli əlavəsi** (tədris Azərbaycan dilində) səhifəsidir; rəsmi PDF-dən
  götürülüb. Tam sənəd və imzalı orijinal üçün aşağıdakı linklərə keçin.
- `nazirlik_tedris_plani_2026_2027.csv` — generatorun oxuduğu fənn saatları.
  Rəsmi cədvəldəki **Dərsdənkənar məşğələlər** sətri ayrıdır; generator yalnız
  fənn saatlarını (`Cəmi`) istifadə edir.
- `mekteb_tedris_plani.csv` — məktəbin öz planı (müqayisə üçün).

Rəsmi mənbə (Nazirlik əmri):
[2026–2027 tədris planları PDF](https://edu.gov.az/uploads/emre-elave/2026/08/tedris-panlari-elaveler.pdf)
və [07.08.2026 tarixli əmr](https://www.direktor.az/posts/20262027-ci-tedris-ili-ucun-tedris-planlari-tesdiq-olundu-pdf-leri-endir).

## Təhsil İnstitutu (ARTI)

Fənn kurikulumları:
[ARTI — Təhsil proqramları](https://arti.edu.az/f%C9%99aliyy%C9%99timiz/m%C9%99zmun-v%C9%99-qiym%C9%99tl%C9%99ndirm%C9%99/umumi-t%C9%99hsil/).

Qeyd: ARTI-dəki **fənn kurikulumları** (məzmun standartları) ilə
Nazirliyin **həftəlik tədris planı** (saat bölgüsü) fərqli sənədlərdir.

Müqayisə:

```bash
python3 Generator/plan_muqayise.py
```

Nəticə: `Hazır_cədvəl/plan_muqayisesi.json`.
