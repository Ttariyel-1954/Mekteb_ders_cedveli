# Tətbiqdən addım-addım istifadə

## 1. Tətbiqi açın

```bash
open Generator/Cedvei_qurma.html
```

və ya `Generator/index.html`.

## 2. Məlumatı yükləyin

- **Nümunə məlumatı yüklə** — 40 siniflik hazır model.
- **Məktəbin qovluğunu seç** — katibənin bütün Excel-ləri bir qovluqdan.
- və ya ayrı-ayrı 7 Excel seçin:
  - `02_otaglar.xlsx`
  - `03_fenler.xlsx`
  - `04_muellimler.xlsx`
  - `06_sinifler.xlsx`
  - `12_tedris_plani_nazirlik.xlsx` — Nazirliyin 2026–2027 planı
  - `13_mekteb_tedris_plani.xlsx` — məktəbin planı (müqayisə)
  - `11_sinif_fenleri.xlsx` ayrıca lazım deyil; plan + müəllimlərdən avtomatik yaradılır.

Yükləndikdən sonra yuxarıda saylar görünməlidir: sinif, müəllim, fənn, otaq.

## 2.1. Fayl yoxlaması

Hər fayl yüklənməzdən əvvəl yoxlanılır. Səhv varsa fayl **yüklənmir** və səbəb göstərilir:

- sütun çatışmazlığı;
- boş və ya təkrar identifikator;
- saatın 1–12 aralığında olmaması;
- `06`-dakı otağın `02`-də, plan/11-dəki sinif/fənn/müəllimin uyğun fayllarda olmaması.

Səhvi düzəldib faylı yenidən yükləyin.

 > `00_mekteb` interfeys üçün məcburi deyil. `01_tedris_ili` ləğv edilib; tədris ili `00`-dədir.

## 2.2. Plan müqayisəsi

Nazirliyin planı `12` və məktəbin planı `13` yükləndikdə:

- fərqli sinif–fənn saatları avtomatik göstərilir;
- və ya əl ilə:

```bash
python3 Generator/plan_muqayise.py
```

Nəticə: `Hazır_cədvəl/plan_muqayisesi.json`.

## 2.3. Məktəb parametrləri

Qaydalar səhifəsinin yuxarısında bütün saylar bir paneldədir:

- sinif sayı;
- müəllim sayı;
- otaq sayı;
- həftəlik dərs;
- 5 gün;
- gündəlik dərs;
- axtarış cəhdi və addım limiti;
- “Ən yaxşı variantı seç” rejimi.

Burada dəyişmək mümkündür:

- V–XI siniflər üçün gündəlik dərs;
- müəllim gündəlik maksimum;
- fənn gündəlik maksimum;
- birinci dərs qadağası;
- axtarış cəhdi;
- addım limiti;
- ən yaxşı variant rejimi.

**Əlavə otaq:** say və növ seçib **«Otaqları tətbiq et»** düyməsini basın; cədvəl yenidən qurulur.

**Yeni müəllim:** ad, soyad, fənn və sinif seçib **«Müəllimi əlavə et»** düyməsini basın. Müəllim həmin fənn üzrə seçilmiş sinifə təyin olunur və cədvəl yenidən qurulur.

**Otaq və müəllim sayı** Excel fayllarından gəlir; sayı dəyişmək üçün
`02_otaglar.xlsx` və `04_muellimler.xlsx` fayllarını dəyişib yenidən yükləyin.

Cədvəl tapılmadıqda:

- **“Parametrləri aç”** — limitləri əl ilə dəyişin;
- **“Yumşalt və yenidən sına”** — müəllim limiti, fənn limiti və birinci dərs
  qadağası yumşaldılır.

## 3. Qaydalara keçin

**“Qaydalara keç”** düyməsi.

### Ümumi

- 1-ci sinifdə RIY, XAR, FIT gündə 1 dəfəyə üstünlük verilir.

- Müəllim gündəlik maksimum.
- Bir fənn gündə maksimum.
- Birinci dərs qadağası.
- Çətin/yüngül fənlər.

### Fənn cədvəli

Hər fənn üçün:

- Gün işarələri — işarəni götürsəniz, həmin gün **qadağan**.
- Saat üstünlüyü: erkən / orta / gec.

### Müəllim cədvəli

Hər müəllim üçün:

- Gün işarələri — işarəni götürsəniz, müəllim həmin gün **dərs keçmir**.
- Gündəlik maksimum.

### Siniflər

Hər sinif üçün gündəlik maksimum.

## 4. Cədvəl yaradılsınun

**“Cədvəl yaradılsın”** düyməsi.

Nəticədə:

- sinif üzrə cədvəl;
- müəllim üzrə cədvəl;
- toqquşma sayı;
- keyfiyyət balı.

## 5. Yoxlayın

- Sinif seçin — həftəlik saat tam olmalıdır.
- Müəllim seçin — bağlı günlərdə dərs olmamalıdır.
- “0 toqquşma” görünməlidir.

## 6. İxrac edin

- **Excel yüklə** — `Dərs_cədvəli.xlsx`; saxlanacaq qovluğu seçə bilərsiniz.
- **CSV yüklə** — maşın oxunaqlı.
- **PDF yüklə** — bütün siniflər üçün çap/PDF; orada `Save as PDF` seçin.

## 7. Avtomatik Excel nəticəsi

7 Excel-i `Gələn_EXSEL/Gələn_EXSEL-lər`-ə qoyub:

```bash
python3 Generator/cedvel_yarat.py --ad "Məktəb adı" --yeniden
```

Nəticə:

```
Hazır_cədvəl/<məktəb_adı>/Dərs_cədvəli.xlsx
```

Bu fayl hər sinif üçün ayrı vərəqdir və məktəbin elektron Excel formatına
idxal üçün nəzərdə tutulub.

## 8. Tez-tez rast gəlinənlər

| Problem | Səbəb | Həll |
|---|---|---|
| “Həll tapılmadı” | Qaydalar çox sıxdır | Bağlı günləri azaldın, limiti artırın |
| XLSX açılmır | İnternet yoxdur | Excel-də CSV UTF-8 kimi saxlayın |
| Sinif yoxdur | Tədris planı yüklənməyib | `12` planını yükləyin |
| Müəllim görünmür | `04_muellimler` səhvdir | `telefon, ad, soyad` sütunlarını yoxlayın |
