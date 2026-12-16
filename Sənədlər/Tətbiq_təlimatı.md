# Tətbiqdən addım-addım istifadə

## 1. Tətbiqi açın

```bash
open Generator/Cedvei_qurma.html
```

və ya `Generator/index.html`.

## 2. Məlumatı yükləyin

- **Nümunə məlumatı yüklə** — 40 sinif, 64 müəllim, 516 sinif-fənn və 1 131 həftəlik saatlıq hazır model.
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

### 2.4. Müəllimlər fənn üzrə

**“Müəllimlər fənn üzrə”** kartında hər fənn üçün ayrıca alt-kart var:

- başlıqda `AZD_say=11` kimi müəllim sayı;
- müəllimlərin adı, soyadı, fəxri adı, elmi dərəcəsi, həftəlik yükü və sinif sayı;
- **“＋ Müəllim əlavə et”** — ad, soyad, fəxri ad və elmi dərəcə daxil edilir;
- **“Sil”** — müəllimi həmin fənnin siyahısından çıxarır.

Dəyişiklikdən sonra həmin fənnin dərs təyinatları mövcud müəllimlər arasında
avtomatik balanslaşdırılır. Müəllim başqa fənlərdə qalırsa, orada qalır;
heç bir fənndə qalmırsa, siyahıdan tam çıxarılır. Yüksək yükü olan fənn
qrupları kartın yuxarısındakı “Müəllim yükü” cədvəlində göstərilir. Kartdakı
müəllim sayları rəsmi planın fənnləri əsasında, hər fənn üçün ayrıca sayılır.

### 2.5. Otaqlar

**“Otaqlar”** kartında otaqlar növünə görə qruplaşdırılır:

- **“İbtidai sinif otaqlarını qur”** — ibtidai siniflər üçün `I-A-sinfi`,
  `I-B-sinfi`, `II-A-sinfi` ... adlarını yaradır və sinfi həmin otağa bağlayır;
- **“2 kimya · 2 fizika · 1 biologiya · 1 h/h”** — xüsusi otaq saylarını
  hədəf həddə gətirir;
- hər otaq kartındakı **“Sil”** otağı silir; otaq sinfin otağıdırsa, sinif
  boş başqa sinif otağına keçir. Boş otaq yoxdursa, silmə bloklanır;
- **“＋ Otaq əlavə et”** — ad, növ, mərtəbə və tutum tələb edir.

I–IV sinifləri öz otaqlarına bağlıdır; onların otaqları ayrılır. V–XI sinifləri
sabit otağa bağlanmır — onların dərsləri I–IV otaqlarından başqa boş otaqlardan
dinamik seçilir. Buna görə `06_sinifler.xlsx`-də `otaq_ad` yalnız ibtidai
siniflərdə doldurulur.

“**Xüsusi otaq tapılmayanda adi sinif otağından istifadə et**” seçimi default
aktivdir. Tətbiq əvvəlcə xüsusi otağı seçməyə çalışır, çatışmazlıq olarsa dərsi
adi sinif otağında yerləşdirir. Sərt rejim üçün işarəni söndürün.

Nümunədə 2 kimya, 2 fizika, 1 biologiya və 1 h/h otağı var. Rəsmi plan üzrə
40 sinif üçün biologiya 44 həftəlik saatdır; 1 otaq həftədə 35 dərs qəbul
edir. Fallback default aktiv olduğundan nümunə 1 biologiya otağı ilə də qurulur;
nəzəri minimum 9, solver 11 biologiya dərsi adi sinifdə göstərir; sərt rejimdə
ikinci biologiya otağı lazımdır.

### 2.6. Tənəffüs diaqramı

**“Dərs vaxtları diaqramı”**nda hər dərsin başlanğıcı/bitməsi və ondan sonrakı
tənəffüs göstərilir. Tənəffüsü seçdikcə növbəti dərslərin vaxtı avtomatik
yenilənir; bu seçim Excel/PDF çıxışına da tətbiq olunur.

### 2.7. Plan cədvəli

**“Nazirliyin 2 nömrəli əlavəsi — fənnlər və həftəlik saatlar”** bölməsində
rəsmi plan fənn × sinif matrisi kimi göstərilir. Rəsmi plan yüklənməyibsə,
xəbərdarlıq verilir. Müəllim kartlarında həftəlik saatlar məhz bu plan əsasında
göstərilir.

Otaq və müəllim dəyişiklikləri sessiya üçündür; qalıcı etmək üçün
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

## 4. Cədvəl yaradılsın

**“Cədvəl yaradılsın”** düyməsi.

Cədvəl üç mərhələdə qurulur: sərbəst sinif cədvəli, min-conflicts tənzimləməsi və yumşaq keyfiyyətin yaxşılaşdırılması. Nəticədə:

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
| “Otaq tutumu” xəbərdarlığı | Xüsusi otaq sayı azdır | “Otaqlar” kartından həmin növdə otaq əlavə edin |
| Müəllim yükü 85%-dən yuxarı | Həmin fənn qrupunda müəllim azdır | “Müəllimlər fənn üzrə” kartından həmin fənnə müəllim əlavə edin |
