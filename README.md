# Məktəb Dərs Cədvəli

**Tam tətbiq şərhi:** [Tətpiqin_şərhi.html](Tətpiqin_şərhi.html)

**Texniki təlimat (cədvəlin hesablanması):** [Cədvəlin_hesablanması.html](Cədvəlin_hesablanması.html)

**Video təlimat (10 dəqiqə 2 saniyə, v9):** [video_telimati/README.md](video_telimati/README.md)

**GitHub ünvanı:** https://github.com/Ttariyel-1954/Mekteb_ders_cedveli/tree/main

**YouTube (Unlisted):** https://youtu.be/OH8ndtfTiLo

Bu layihə bir məktəbin dərs cədvəlini **Excel faylları əsasında** qurmaq üçün hazırdır.
Məktəbin katibəsi ilkin Excel-ləri verir; direktor, müavin və ya zavuç brauzerdə
tətbiqi açıb cədvəli qurur, yoxlayır və Excel kimi ixrac edir.

- Tətbiq **bir məktəb** üçün nəzərdə tutulub.
- Şagird və valideyn məlumatı tələb olunmur.
- İbtidai siniflər (1–4) də cədvələ daxildir.
- Nəticə **hər sinif üçün ayrı vərəq** olan `Dərs_cədvəli.xlsx` faylıdır.

Repo: `https://github.com/Ttariyel-1954/Mekteb_ders_cedveli.git`

---

## 1. GitHub-dan açmaq — 2 dəqiqə

### Variant A: ZIP

1. GitHub səhifəsində `Code` → `Download ZIP` basın.
2. ZIP-i açın.
3. `Generator/Cedvei_qurma.html` faylını iki dəfə klikləyin.

### Variant B: Git ilə

```bash
git clone https://github.com/Ttariyel-1954/Mekteb_ders_cedveli.git
cd Mekteb_ders_cedveli
open Generator/Cedvei_qurma.html        # macOS
start Generator\Cedvei_qurma.html       # Windows
```

> **Python bu mərhələdə lazım deyil.** Brauzer interfeysi işləyir.
> `XLSX` oxumaq üçün brauzerin internetə çıxışı olmalıdır; internet yoxdursa,
> Excel-də `Fayl → Fərqli saxla → CSV UTF-8` edib CSV yükləyin.

---

## 2. Kim nə edir

| Rol | Vəzifə |
|---|---|
| Məktəb katibəsi | `Gələn_EXSEL` fayllarını hazırlayır |
| Direktor / müavin / zavuç | Tətbiqdə faylları yükləyir, parametrləri dəyişir, cədvəli qurur |
| Zavuç | Nəticəni yoxlayır və `Dərs_cədvəli.xlsx` faylını saxlayır |

---

## 3. Hansı Excel faylları lazımdır?

Fayllar `Gələn_EXSEL/Gələn_EXSEL-lər/` qovluğuna qoyulur.

| Fayl | Məzmun | Nümunə |
|---|---|---|
| `00_mekteb.xlsx` | Məktəb adı, tədris ili | `ad, tedris_ili` |
| `02_otaglar.xlsx` | Otaq nömrəsi, mərtəbə, təyinat, tutum | `otaq_nomresi, mertebe, teyinat, tutum` |
| `03_fenler.xlsx` | Fənn kodları və adları | `kod, ad` |
| `04_muellimler.xlsx` | Müəllimlər | `telefon, ad, soyad, fenler, fexri_ad, elmi_derece` |
| `06_sinifler.xlsx` | Siniflər, ibtidai sinif otağı, növbə | `ad, grade, parallel, otaq_ad, növbə` |
| `12_tedris_plani_nazirlik.xlsx` | nazirliyin planı | `sinif, fen_kod, heftelik_saat` |
| `13_mekteb_tedris_plani.xlsx` | Məktəbin öz planı | eyni sütunlar |

`11_sinif_fenleri.xlsx` ayrıca lazım deyil: müəllim təyinatları plan və
`04_muellimler` əsasında avtomatik yaradılır.

> **Otaq qaydası:** `06_sinifler.xlsx`-də `otaq_ad` yalnız I–IV siniflərində
> doldurulur (məsələn `I-A-sinfi`). V–XI sinifləri sabit otağa bağlanmır;
> `otaq_ad` boş buraxılır. Tətbiq V–XI dərslərini cədvəl qurarkən ibtidai
> sinif otaqlarından başqa boş otaqlardan dinamik seçir.

**Sertifikasiya balları, şagird və valideyn məlumatı tələb olunmur.**

---

## 4. Tətbiqdən addım-addım istifadə

### Addım 1. Tətbiqi açın

`Generator/Cedvei_qurma.html` (və ya `Generator/Cedveller.html`).

### Addım 2. Məlumatı yükləyin

- **“Nümunə məlumatı yüklə”** — 40 sinif, 64 müəllim, 516 sinif-fənn, 1 131 həftəlik saat (rəsmi plan əsasında);
- **“Məktəbin qovluğunu seç”** — katibənin bütün Excel-ləri bir qovluqdan;
- və ya faylları ayrı-ayrı seçin.

Yükləmədən sonra yuxarıda saylar görünməlidir: sinif, müəllim, fənn, otaq.

### Addım 3. Fayl yoxlaması

Hər fayl dərhal yoxlanılır. Səhv varsa fayl **yüklənmir** və səbəb yazılır:

- sütun çatışmır;
- boş və ya təkrar identifikator;
- həftəlik saat 1–12 aralığında deyil;
- otaq, sinif, fənn və ya müəllim bir-birinə uyğun deyil.

Səhvi düzəldib faylı yenidən yükləyin.

### Addım 4. Məktəb parametrləri

Qaydalar səhifəsinin yuxarısındakı paneldə göstərilir:

- sinif sayı;
- müəllim sayı;
- otaq sayı;
- həftəlik dərs;
- 5 gün;
- gündəlik dərs;
- axtarış cəhdi;
- addım limiti.

Buradan dəyişmək olar:

- gündəlik dərs (V–XI);
- müəllim gündəlik maksimumu;
- fənn gündəlik maksimumu;
- birinci dərs qadağası;
- axtarış cəhdi;
- addım limiti;
- “Ən yaxşı variantı seç”.

**Tənəffüs diaqramı:** “Dərs vaxtları diaqramı”nda hər dərsin başlanğıcı, bitməsi
və ondan sonrakı tənəffüs göstərilir. Tənəffüsü seçdikcə növbəti dərslərin vaxtı
avtomatik yenilənir və bu seçim Excel/PDF çıxışına da tətbiq olunur.

**Müəllimlər fənn üzrə:** hər fənn üçün ayrıca kart var. Kartın başında
`AZD_say=11` kimi müəllim sayı, altında ad, soyad, fəxri ad, elmi dərəcə,
həftəlik yük və sinif sayı göstərilir. “＋ Müəllim əlavə et” forması ilə müəllim
əlavə edilir, “Sil” düyməsi ilə həmin fənndən çıxarılır. Dəyişiklikdən sonra
fənnin sinif-fənn təyinatları mövcud müəllimlər arasında avtomatik
balanslaşdırılır. Silinən müəllim başqa fənlərdə qalırsa, orada qalır; heç bir
fəndə qalmırsa, müəllim siyahısından tam çıxarılır.

**Otaqlar:** otaqlar növünə görə qruplaşdırılır. Düymələr:

- **“İbtidai sinif otaqlarını qur”** — hər ibtidai sinif üçün otağı
  `I-A-sinfi`, `I-B-sinfi`, `II-A-sinfi` və s. adlandırır və sinfi həmin otağa bağlayır.
- **“2 kimya · 2 fizika · 1 biologiya · 1 h/h”** — xüsusi otaq saylarını
  standart hədəfə gətirir.
- Hər otaq kartındakı **“Sil”** otağı silir; otaq bir sinfin otağıdırsa, sinif
  avtomatik boş başqa sinif otağına keçir. Boş otaq yoxdursa, silmə bloklanır.
- **“＋ Otaq əlavə et”** ilə ad, növ, mərtəbə və tutum verilir.

**Ibtidai siniflər (I–IV)** öz otaqlarına bağlıdır və həmin otaqlar onlar üçün
ayrılır. **V–XI sinifləri** sabit otağa bağlanmır; onlar I–IV otaqlarından başqa
boş otaqlardan (ilk növbədə ümumi sinif otaqlarından) dinamik istifadə edirlər.
Buna görə cədvəldə V–XI sinfinin otağı dərsdən dərsə dəyişir.

“**Xüsusi otaq tapılmayanda adi sinif otağından istifadə et**” seçimi
default olaraq aktivdir. Tətbiq əvvəlcə xüsusi otağı (laboratoriya, idman,
musiqi və s.) yerləşdirməyə çalışır; otaq çatışmazlığı olarsa, dərsi adi
sinif otağında yerləşdirir. Nəticədə “Otaq istifadəsi” sətri neçə dərsin
xüsusi otaq əvəzinə adi sinifdə keçdiyini göstərir. Sərt rejim üçün işarəni
söndürün; onda xüsusi otaq çatışmazlığı cədvəli bloklayır.

Rəsmi plan fənnləri və həftəlik saatları “Nazirliyin 2 nömrəli əlavəsi” plan
cədvəlində (fənn × sinif) göstərilir; müəllim kartlarında da həmin saatlar
istifadə olunur.

> Otaq və müəllim dəyişiklikləri sessiya üçündür; qalıcı etmək üçün
> `02_otaglar.xlsx` / `04_muellimler.xlsx` fayllarını yeniləyin. Otaq çatışmazlığı
> (məsələn, 1 biologiya otağı ilə 44 həftəlik biologiya saatı) cədvəl qurmadan
> əvvəl avtomatik xəbərdarlıq kimi göstərilir.

> **Nümunə barədə qeyd:** nümunə məlumatında 2 kimya, 2 fizika, 1 biologiya və
> 1 h/h otağı var. Rəsmi plan üzrə 40 sinif üçün biologiya 44 həftəlik saatdır;
> 1 otaq həftədə 5 × 7 = 35 dərs qəbul edir. Fallback rejimi default aktiv
> olduğundan nümunə 1 biologiya otağı ilə də cədvəl qurur: nəzəri minimum 9 biologiya
> dərsi adi sinifdədir; solver bu nümunədə 11 biologiya dərsini adi sinifdə göstərir, qalanı laboratoriyada. Sərt rejimdə isə ikinci
> biologiya otağı tələb olunur.

### Addım 5. Planı yoxlayın

`12_tedris_plani_nazirlik` və `13_mekteb_tedris_plani` yüklənəndə:

- fərqli sinif–fənn saatları avtomatik göstərilir;
- məktəb planı 2 nömrəli əlavə ilə tam eynidirsə, **0 fərq** yazır.

Əl ilə:

```bash
python3 Generator/plan_muqayise.py
```

### Addım 6. Qaydalara keçin

- Müəllim günləri;
- fənn günləri;
- birinci dərs qadağası;
- gündəlik limitlər;
- fənnin saat üstünlüyü.

### Addım 7. Cədvəli qurun

**“Cədvəl yaradılsın”** düyməsi.

Nəticədə:

- **optimallaşdırma hesabatı** — neçə cəhd, neçə addım, uğurlu cəhdlər;
- **itki funksiyasının nəticəsi** — itki və keyfiyyət balı;
- **zəif yerlər** — kritik qaydalar və resurs çatışmazlıqları;
- sinif cədvəli;
- müəllim cədvəli;
- toqquşma sayı;
- keyfiyyət balı;
- itki balı;
- xarakteristika və kritik yerlər.

### Addım 8. Yoxlayın və ixrac edin

- **Excel yüklə** — `Dərs_cədvəli.xlsx`; brauzer imkan verirsə **saxlama yerini seçirsiniz**;
- **PDF yüklə** — bütün siniflər üçün çap/PDF pəncərəsi açılır, orada “Save as PDF” və qovluq seçirsiniz;
- **CSV yüklə**.

### Çıxışda nə var?

Hər dərs sətri üçün:

- sinif otağının nömrəsi;
- fənn kodu və fənn adı;
- dərsin başlama və bitmə vaxtı;
- müəllimin adı, soyadı;
- fəxri adı;
- elmi dərəcəsi;
- gün və dərs nömrəsi.

Excel faylında:

- `Xülasə` vərəqi;
- hər sinif üçün ayrı vərəq;
- `İdxal` vərəqi (bütün dərslər bir cədvəldə).

Dərs vaxtları parametrlər panelindən dəyişdirilir:

- dərsin başlanğıcı (default `08:20`);
- dərs müddəti (default `45` dəqiqə);
- fasilələr (default `5,5,5,20,5,5,0`).

Default cədvəl:

| Dərs | Başlanma | Bitmə | Sonrakı fasilə |
|---|---|---|---|
| 1 | 08:20 | 09:05 | 5 dəq |
| 2 | 09:10 | 09:55 | 5 dəq |
| 3 | 10:00 | 10:45 | 5 dəq |
| 4 | 10:50 | 11:35 | 20 dəq |
| 5 | 11:55 | 12:40 | 5 dəq |
| 6 | 12:45 | 13:30 | 5 dəq |
| 7 | 13:35 | 14:20 | — |

**Saxlama yeri:** Chrome/Edge `showSaveFilePicker` dəstəkləyirsə, Excel üçün
qovluğu siz seçirsiniz. Dəstəklənmirsə, fayl brauzerin `Downloads` qovluğuna düşür.
PDF üçün çap pəncərəsində `Save as PDF` və istədiyiniz qovluğu seçin.

---

## 5. Cədvəl alınmırsa nə etməli?

Mesajda iki şey göstərilir:

- **resurs səbəbi** — müəllim, otaq və ya sinif limiti;
- **son yoxlanan sinif, gün və dərs**.

Resurs məsləhəti:

- **Müəllim:** müəllimin həftəlik yükü limitdən çoxdursa → həmin fənn üçün
  müəllim əlavə edin.
- **Otaq:** tələb olunan növ otaq yoxdursa → həmin növdə otaq əlavə edin.
- **Sinif/fənn:** limit çatışmırsa → gündəlik limiti və ya fənn limitini
  yoxlayın.
- Heç biri deyilsə → bu, **axtarış limitidir**: cəhd sayını və ya addım
  limitini artırın.

Düymələr:

- **Parametrləri aç** — panelə qayıdır;
- **Yumşalt və yenidən sına** — müəllim limiti, fənn limiti və birinci dərs
  qadağası yumşaldılır.

Məqsəd **minimum resursla** uyğun cədvəl qurmaqdır. Müəllim və ya otaq əlavə
etməzdən əvvəl resurs məsləhətini oxuyun.

---

## 6. 2 nömrəli əlavə və vacib rəqəmlər

Bu layihə **Elm və Təhsil Nazirliyinin 07.08.2026 tarixli
3-29/3-2-428F/2026 nömrəli əmrinin 2 nömrəli əlavəsi** əsasında işləyir.

Rəsmi plan:

| Sinif | Fənn saatları (Cəmi) | Dərsdənkənar | Yekun |
|---|---:|---:|---:|
| 1 | 22 | 1 | 23 |
| 2 | 23 | 1 | 24 |
| 3 | 24 | 1 | 25 |
| 4 | 24 | 1 | 25 |
| 5 | 25 | 1 | 26 |
| 6 | 28 | 1 | 29 |
| 7 | 31 | 1 | 32 |
| 8 | 32 | 2 | 34 |
| 9 | 33 | 2 | 35 |
| 10 | 32 | 2 | 34 |
| 11 | 32 | 2 | 34 |

Tətbiq yalnız **fənn saatlarını (Cəmi)** cədvələ salır. Rəsmi əlavədəki
**Dərsdənkənar məşğələlər** ayrıca sətirdir və dərs cədvəlinə daxil edilmir.

- 3-cü sinifdə `AZD` 9; fənn saatlarının cəmi **24** (Yekun 25).
- 3-B: **24 saat** (Yekun 25).
- 8-ci: **32**, 9-cu: **33**, 11-ci: **32** (Yekun 34/35/34); 5 gün × 7 = 35.
- İbtidai siniflərdə gündəlik maksimum seçimi yoxdur.
- `AZD` üçün gündəlik maksimum **2** qalmalıdır; `1` etsəniz 3-cü sinif
  ana dili saatları sığmaz.
- `AZD2` 2 nömrəli əlavədə yoxdur; 3 nömrəli (digər dillər) əlavəsindədir.
- 2 nömrəli əlavədə `LEZ` yoxdur.

Rəsmi mənbə:

[2026–2027 tədris planları PDF](https://edu.gov.az/uploads/emre-elave/2026/08/tedris-panlari-elaveler.pdf)

---

## 7. Optimallaşdırma

Cədvəl üç mərhələdə qurulur:

1. Hər sinif üçün sərbəst cədvəl (müəllim toqquşması olmadan) qurulur.
2. **Min-conflicts tənzimləməsi** ilə müəllim/otaq/gün toqquşmaları və müəllimin
   gündəlik limiti qlobal səviyyədə aradan qaldırılır.
3. Xüsusi otaqlar (laboratoriya, idman, musiqi və s.) mümkün qədər istifadə
   edilir; fallback rejimində çatışmayan dərslər adi sinfə keçir.
4. Sərt qaydalar saxlanmaqla yumşaq keyfiyyət yaxşılaşdırılır (çətin fənlərin
   erkən dərslərə yığılması, fənn üçün seçilmiş saat üstünlüyü və s.).

**10 cəhd** (dəyişdirilə bilər) müxtəlif təsadüfi tənzimləmə yolları sınayır;
“Ən yaxşı variantı seç” işarəlidirsə, ən yüksək keyfiyyətli nəticə saxlanılır.
“Addım limiti” hər cəhd üçün tənzimləmə addımlarının üst həddidir.

```
itki =
  10 × (müəllim toqquşması + otaq toqquşması + sinif toqquşması)
  + 2 × birinci dərs qadağası pozuntusu
  + 0,5 × gec dərsdə çətin fənn
```

`keyfiyyət = 100 − itki`.

Bu, neyroşəbəkə deyil; yoxlama + min-conflicts tənzimləməsi + itki
minimallaşdırmasıdır. Tam qlobal optimal zəmanəti yoxdur, amma cəhdləri artırmaq
daha yaxşı nəticə verə bilər.

---

## 8. Python ilə avtomatik Excel (əlavə)

Brauzer interfeysi əsasdır. Python yalnız:
- komanda satırından toplu Excel yaratmaq;
- plan müqayisəsi;

üçün lazımdır.

**Tətbiqin brauzer interfeysi üçün Python quraşdırmaq lazım deyil.**  
Bu addım yalnız komanda sətrindən Excel yaratmaq üçündür.

macOS / Linux:

```bash
cd ~/Məktəb_ERP_Yeni
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 Generator/cedvel_yarat.py --ad "Məktəb adı" --yeniden
```

Windows:

```bat
cd C:\Mekteb_ders_cedveli
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python Generator\cedvel_yarat.py --ad "Məktəb adı" --yeniden
```

> Homebrew Python-da `error: externally-managed-environment` görünürsə,
> `--break-system-packages` işlətməyin. Yuxarıdakı kimi `.venv` yaradın.

Nəticə:

```
Hazır_cədvəl/<məktəb_adı>/
├── Dərs_cədvəli.xlsx
├── Dərs_cədvəli.csv
├── hesabat.json
└── README.md
```

Brauzer interfeysindən yüklədiyiniz Excel/PDF `Hazır_cədvəl` qovluğuna
avtomatik yazılmır; onlar seçdiyiniz qovluğa və ya `Downloads`-a düşür.
Komanda sətri ilə yazmaq üçün `--cixis` istifadə edin:

```bash
python3 Generator/cedvel_yarat.py --ad "Məktəb adı" --cixis "/istədiyiniz/qovluq" --yeniden
```

Plan müqayisəsi:

```bash
python3 Generator/plan_muqayise.py
```

Nümunə məlumatını Excel fayllarından və rəsmi tədris planından yenidən yaratmaq:

```bash
python3 Generator/demo_yenile.py
```

Bu skript `Generator/Cedvei_qurma.html` içindəki nümunə məlumatını yeniləyir;
rəsmi planı, sinif-fənn təyinatlarını və müəllim məlumatlarını götürür.

---

## 9. Qovluq strukturu

```text
Mekteb_ders_cedveli/
├── README.md
├── requirements.txt
├── .gitignore
├── Gələn_EXSEL/
│   └── Gələn_EXSEL-lər/      7 ilkin Excel
├── Tədris_planları/
│   ├── nazirlik_tedris_plani_2026_2027.csv
│   ├── mekteb_tedris_plani.csv
│   ├── Nazirlik_2026-2027_tedris_planlari.pdf
│   └── README.md
├── Generator/
│   ├── Cedvei_qurma.html     əsas interfeys
│   ├── Cedveller.html
│   ├── index.html
│   ├── 02b_cedvel_qur.py
│   ├── cedvel_yarat.py
│   ├── plan_muqayise.py
│   ├── demo_yenile.py
│   └── qaydalar/
├── Hazır_cədvəl/             generator çıxışı
└── Sənədlər/
    └── Tətbiq_təlimatı.md
```

---

## 10. Tez-tez verilən suallar

**XLSX faylı açılmır.**
Brauzerin interneti yoxdursa, Excel-də CSV UTF-8 kimi saxlayıb yükləyin.

**“Fayl yüklənmədi” yazır.**
Səbəb mesajını oxuyun: sütun, təkrar identifikator, saat və ya istinad səhvidir.
Düzəldib yenidən yükləyin.

**3-B üçün “Həll tapılmadı” yazır.**
3-B 24 saatdır; 5 gün × 7 = 35-ə sığır. `AZD` limitini 1 etməyin.

**Məktəb planı fərqlidir.**
`12` Nazirliyin, `13` məktəbin planıdır. Fərqlər avtomatik göstərilir.

**Müəllim və otaq sayını necə dəyişim?**
Onlar Excel-dən gəlir, amma tətbiqdə “Müəllimlər fənn üzrə” və “Otaqlar”
kartlarından sessiya içində dəyişdirilə bilər. Qalıcı dəyişiklik üçün
`02_otaglar.xlsx` / `04_muellimler.xlsx` fayllarını yeniləyin.

**Nümunədə 1 biologiya otağı ilə cədvəl qurulurmu?**
Bəli. “Xüsusi otaq tapılmayanda adi sinif otağından istifadə et” seçimi aktiv
olduqda nümunə 1 biologiya otağı ilə də cədvəl qurulur; nəzəri minimum 9 biologiya
dərsi adi sinifdədir; solver bu nümunədə 11 biologiya dərsini adi sinifdə göstərir, qalanı laboratoriya otağında. Sərt rejim üçün seçimi
söndürün — o zaman ikinci biologiya otağı tələb olunur.

**Məlumatlar GitHub-a gedirmi?**
Repoda yalnız nümunə məlumatlar var. Real şagird/valideyn məlumatı yazmayın.

---

## 11. Təhlükəsizlik və məxfilik

- Şagird və valideyn şəxsi məlumatlarını bu repoya yerləşdirməyin.
- Real məktəb məlumatları üçün ayrıca private repo və ya şifrələnmiş qovluq istifadə edin.
- Müəllim telefonları yalnız cədvəl qurmaq üçün istifadə olunur.

---

## 12. Dəstək

- Tətbiq təlimatı: [`Sənədlər/Tətbiq_təlimatı.md`](Sənədlər/Tətbiq_təlimatı.md)
- Plan faylları: [`Tədris_planları/README.md`](Tədris_planları/README.md)
- Generator: [`Generator/README.md`](Generator/README.md)

Məktəb öz planını və məlumatlarını dəyişəndə tətbiqin kodu dəyişmir;
yalnız Excel fayllarını yeniləmək kifayətdir.
