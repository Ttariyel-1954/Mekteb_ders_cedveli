# Məktəb Dərs Cədvəli — video təlimat ssenarisi

- **Video:** 1920×1080, 30 fps, H.264 / AAC Mono, 48 kHz
- **Müddət:** 7 dəqiqə 7 saniyə
- **Səs:** Microsoft Edge TTS, `az-AZ-BanuNeural`, sürət −4%
- **Altyazı:** 92 cue, Azərbaycanca SRT
- **Slayd:** 22 kadr

## Kadrlar

### 01 · 00:00:00–00:00:12 — Giriş

**Ekranda:** Başlıq kadrı: 5 günlük cədvəl təsviri; 40 sinif · 64 müəllim · 1 131 həftəlik dərs nişanları.

**Danışıq:** Salam! Bu qısa video Məktəb Dərs Cədvəli tətbiqini sıfırdan istifadə etməyi göstərir. Əvvəlcə bu proqramın niyə vacib olduğunu qısaca deyim.

### 02 · 00:00:12–00:00:40 — Dərs cədvəlinin rolu

**Ekranda:** Üç kart: “Toqquşmasız iş”, “Balanslı yük”, “Səmərəli resurs”.

**Danışıq:** Dərs cədvəli məktəbin gündəlik ritmidir: hansı sinfin nə vaxt, hansı müəllimlə və hansı otaqda oxuyacağını müəyyən edir. Yaxşı qurulmuş cədvəl müəllim və otaq toqquşmalarını aradan qaldırır, şagirdlərin günlük yükünü balanslaşdırır və dərs vaxtından səmərəli istifadə edir. Optimal cədvəl bütün sərt qaydaları qoruyub saxlamaqla, çətin fənləri daha münasib saatlara yerləşdirir və dərs prosesini daha proqnozlaşdırıla bilən edir.

### 03 · 00:00:40–00:00:56 — Tətbiq nə edir?

**Ekranda:** Tətbiqin ilk ekranı və tətbiqin imkanları.

**Danışıq:** Tətbiq brauzerdə işləyir, server və Python tələb etmir. Excel fayllarını oxuyur, müəllim və otaq yükünü nəzərə alan cədvəl qurur, nəticəni Excel, PDF və CSV kimi ixrac edir. İndi onu GitHub-dan endirək.

### 04 · 00:00:56–00:01:08 — GitHub-dan yükləmə

**Ekranda:** GitHub repo səhifəsi; Code → Download ZIP vurğulanıb.

**Danışıq:** GitHub-da Ttariyel-1954 istifadəçisinin Mekteb_ders_cedveli layihəsini açın. Yaşıl Code düyməsini basın və siyahıdan Download ZIP seçin.

### 05 · 00:01:08–00:01:32 — ZIP-i açın və işə salın

**Ekranda:** Addım kartları və qovluq ağacı: ZIP → Generator → Cedvei_qurma.html.

**Danışıq:** Yüklənən ZIP faylını açın. İçindəki Generator qovluğuna keçin və Cedvei_qurma.html faylına iki dəfə klikləyin. Tətbiq Chrome və ya Edge brauzerində açılacaq. XLSX fayllarını oxumaq üçün internet lazımdır. İnternet yoxdursa, Excel fayllarını CSV UTF-8 kimi saxlayıb yükləyin.

### 06 · 00:01:32–00:02:01 — Excel məlumatları

**Ekranda:** 7 Excel faylının adları və vacib sütunları.

**Danışıq:** Məlumatları məktəb hazırlayır. Gələn Excel qovluğunda yeddi fayl olmalıdır: məktəb, otaqlar, fənlər, müəllimlər, siniflər, nazirliyin planı və məktəbin planı. Sütun adlarını dəyişməyin. Məsələn, müəllimlər faylında telefon, ad, soyad, fənlər, fəxri ad və elmi dərəcə sütunları olur. On birinci sinif-fənn faylı məcburi deyil: proqram onu plan və müəllimlərdən avtomatik yaradır.

### 07 · 00:02:01–00:02:30 — Tədris planı haradan?

**Ekranda:** Rəsmi tədris planı mənbəyi və 12/13 fayllarının izahı.

**Danışıq:** Nazirliyin planı Tədris_planları qovluğundadır. Orada rəsmi PDF və ondan çıxarılmış CSV faylı var. Tətbiqə 12_tedris_plani_nazirlik.xlsx faylını verirsiniz. Məktəbin öz planı isə 13_mekteb_tedris_plani.xlsx adlanır və müqayisə üçün istifadə olunur. Hər iki faylda sinif, fənn kodu və həftəlik saat sütunları var. Yalnız fənn saatları götürülür; dərsdənkənar məşğələlər cədvələ daxil edilmir.

### 08 · 00:02:30–00:02:42 — Məlumat ekranı

**Ekranda:** Məlumat ekranı: qovluq seçimi, fayl seçimləri, sürüşdürmə sahəsi.

**Danışıq:** İndi tətbiqdə birinci ekranı göstərək. Burada bütün faylları olan məktəb qovluğunu seçə, hər faylı ayrıca yükləyə və ya onları sürüşdürüb sahəyə ata bilərsiniz.

### 09 · 00:02:42–00:03:08 — Yükləmə nəticəsi

**Ekranda:** Nümunə məlumatın yüklənməsi: saylar və plan uyğunluğu.

**Danışıq:** Yükləmə tamamlananda aşağıda sinif, müəllim, fənn və otaq sayları görünür. Bu nümunədə 40 sinif, 64 müəllim, 59 otaq və 1131 həftəlik dərs var. Proqram planları da müqayisə edir; fərq varsa, ayrıca göstərilir. Səhv olan fayl yüklənmir və səbəbi yazılır. Sınamaq üçün Nümunə məlumatı yüklə düyməsindən istifadə edə bilərsiniz.

### 10 · 00:03:08–00:03:24 — Məktəb parametrləri

**Ekranda:** Məktəb parametrləri kartı; gündəlik dərs, dərs vaxtları, axtarış və limitlər.

**Danışıq:** Qaydalar bölməsində əvvəlcə məktəb parametrləri gəlir. Burada gündəlik dərs sayı, dərsin başlanğıcı, dərs müddəti, axtarış cəhdi, addım limiti və ən yaxşı variantı seç seçimi var. Bu dəyərlər cədvəlin necə qurulacağına təsir edir.

### 11 · 00:03:24–00:03:37 — Dərs vaxtları diaqramı

**Ekranda:** Dərs vaxtları diaqramı.

**Danışıq:** Dərs vaxtları diaqramında hər dərsin başlanğıcını, müddətini və tənəffüsləri dəyişmək olar. Bir tənəffüsü dəyişəndə növbəti dərslərin vaxtı avtomatik yenilənir.

### 12 · 00:03:37–00:03:57 — Müəllimlər fənn üzrə

**Ekranda:** Müəllimlər fənn üzrə kartları və müəllim yükü.

**Danışıq:** Müəllimlər fənn üzrə bölməsində hər fənnin müəllimləri görünür. Ad, soyad, fəxri ad, elmi dərəcə qeyd olunur. Müəllim əlavə edə, silə və müəllim yükü ilə bağlı xəbərdarlığa baxa bilərsiniz. Sildiyiniz müəllimin dərsləri həmin fənnin digər müəllimləri arasında bölünür.

### 13 · 00:03:57–00:04:16 — Otaqlar

**Ekranda:** Otaqlar bölməsi və otaq fallback seçimi.

**Danışıq:** Otaqlar bölməsində sinif otaqları və laboratoriya, idman, musiqi kimi xüsusi otaqlar var. Xüsusi otaq çatışmayanda adi sinif otağından istifadə et seçimi aktivdirsə, cədvəl yenə qurulur. Bu seçimi söndürsəniz, xüsusi otaq tələbi sərt olur və çatışmazlıq əvvəlcədən göstərilir.

### 14 · 00:04:16–00:04:39 — Ümumi qaydalar

**Ekranda:** 2. Ümumi qaydalar kartı.

**Danışıq:** Ümumi qaydalarda müəllimin gündəlik maksimumu, bir fənnin gündəlik maksimumu və birinci dərs qadağası var. Məsələn, idman və musiqi birinci dərsdə olmasın deyə seçə bilərsiniz. Son dərsdə üstünlük, çətin fənlər üçün erkən saat, yüngül fənlər üçün gec saat seçilir. Günlərin yükü ilə həftənin hansı gününün daha yüklü olacağını tənzimləyirsiniz.

### 15 · 00:04:39–00:04:51 — Fənn üzrə gün və saat

**Ekranda:** Fənn üzrə gün və saat cədvəli.

**Danışıq:** Fənn üzrə gün və saat cədvəlində hər fənnin bağlı günlərini və saat üstünlüyünü seçirsiniz. Məsələn, riyaziyyat üçün erkən saat seçə bilərsiniz.

### 16 · 00:04:51–00:04:58 — Müəllim üzrə günlər

**Ekranda:** Müəllim üzrə günlər cədvəli.

**Danışıq:** Müəllim üzrə günlər bölməsində müəllimin işləmədiyi günləri və gündəlik maksimumunu dəyişirsiniz.

### 17 · 00:04:58–00:05:10 — V–XI siniflər üzrə gündəlik maksimum

**Ekranda:** V–XI siniflər üzrə gündəlik maksimum.

**Danışıq:** Beşinci sinifdən on birinci sinifə qədər hər sinif üçün ayrıca gündəlik dərs limiti təyin edilir. Bütün dəyişikliklərdən sonra cədvəli yenidən yaratmaq lazımdır.

### 18 · 00:05:10–00:05:28 — Cədvəli yaradın

**Ekranda:** “Cədvəl yaradılsın →” düyməsi vurğulanıb.

**Danışıq:** Qaydalar hazırdır. Aşağıdakı Cədvəl yaradılsın düyməsini basın. Proqram əvvəlcə hər sinif üçün sərbəst cədvəl qurur, sonra toqquşmaları tənzimləyir və ən yaxşı variantı seçir. Bu nümunədə 10 cəhdin hamısı uğurlu olur.

### 19 · 00:05:28–00:05:46 — Nəticə

**Ekranda:** Nəticə: KPI-lar və optimallaşdırma hesabatı.

**Danışıq:** Nəticə belə görünür: 40 sinif, 1131 dərs, sıfır toqquşma, keyfiyyət 82 bal, itki 18. Optimallaşdırma hesabatı cəhdlərin sayını və addımları göstərir. Aşağıda itki funksiyası, xarakteristika və zəif yerlər izah olunur.

### 20 · 00:05:46–00:06:08 — Cədvəl və ixrac

**Ekranda:** Sinif və müəllim cədvəlləri; Excel, PDF, CSV ixracı.

**Danışıq:** Aşağıda sinif cədvəli var. Hər dərsin günü, saatı, fənn, müəllim və otağı göstərilir. Yuxarıdan sinif seçə, yan tərəfdə müəllim cədvəlinə baxa bilərsiniz. Excel yüklə düyməsi hər sinif üçün ayrı vərəq olan Excel faylı yaradır. PDF çap üçün, CSV isə məlumat mübadiləsi üçündür.

### 21 · 00:06:08–00:06:54 — Riyazi optimallaşdırma

**Ekranda:** Riyazi optimallaşdırma: mərhələlər və itki funksiyası.

**Danışıq:** İndi qısaca riyazi əsas. Bu, məhdudiyyət məmnunluğu problemidir: eyni saatda bir müəllim, bir otaq və bir sinif yalnız bir dərsdə iştirak edə bilər. Gündəlik limitlər, bağlı günlər və birinci dərs qadağası kimi sərt şərtlər var. Proqram sərbəst cədvəl qurur, sonra minimum toqquşma, yəni min konfliktlər tənzimləməsi və yerli axtarışla həlli yaxşılaşdırır. İtki funksiyası toqquşmaları, birinci dərs qadağasını və gec saatlarda çətin fənni cərimələyir. Məqsəd bu itkini minimuma endirməkdir. Bu, neyroşəbəkə deyil; deterministik evristik axtarışdır. Qlobal optimal zəmanəti yoxdur, amma cəhd və addım sayını artırmaqla nəticəni yaxşılaşdırmaq olar.

### 22 · 00:06:54–00:07:07 — Yekun

**Ekranda:** Yekun: GitHub linki, QR kod və növbəti addımlar.

**Danışıq:** Beləliklə: GitHub-dan endirin, Excel fayllarını hazırlayın, qaydaları seçin və cədvəli yaradın. Layihə, nümunə fayllar və təlimatlar GitHub-dadır. Uğurlar!

## Ümumi qeyd

Nəticə 40 sinif, 64 müəllim, 59 otaq, 516 sinif–fənn sətri və 1131 həftəlik dərs olan nümunə məlumat üzrədir. Proqram evristik axtarışla yüksək keyfiyyətli həll tapır; qlobal optimal zəmanəti vermir.
