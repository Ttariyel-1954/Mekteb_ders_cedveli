# Məktəb Dərs Cədvəli — video təlimat (v9)

Bu qovluqda tətbiqin video təlimatı, altyazısı, YouTube sənədləri və lokal oynatma səhifəsi var.

| Fayl | Nədir? |
|---|---|
| [Mekteb_Ders_Cedveli_video_telimati.mp4](Mekteb_Ders_Cedveli_video_telimati.mp4) | 1920×1080, 30 fps, 10:02 dəqiqə, tək Azərbaycanca kişi səsli video, 26 kadr |
| [Mekteb_Ders_Cedveli_video_telimati.srt](Mekteb_Ders_Cedveli_video_telimati.srt) | YouTube altyazısı — 139 cue |
| [thumbnail.jpg](thumbnail.jpg) | 1280×720 thumbnail |
| [ssenari.md](ssenari.md) | Kadr-kadr danışıq mətni, vaxtlar və tələffüz lüğəti |
| [YouTube_metadatalari.md](YouTube_metadatalari.md) | Başlıq, təsvir, teqlər, 17 bölmə, yükləmə addımları |
| [GitHub_linki.txt](GitHub_linki.txt) | Kopyalamaq üçün tam GitHub ünvanı |
| [oynatma.html](oynatma.html) | Brauzerdə “▶ Videonu başlat” / “🔊 Səsi aç” düymələri olan lokal pleyer |
| [oynatma_server.py](oynatma_server.py) | HTTP Range dəstəkli kiçik lokal server (video axtarışı üçün) |

## GitHub ünvanı

**Layihə:** https://github.com/Ttariyel-1954/Mekteb_ders_cedveli/tree/main

Bu ünvan video təsvirində və pleyer səhifəsində də var. Pleyerdəki **“Kopyala”** düyməsi linki bir kliklə mübadilə buferinə yazır. `GitHub_linki.txt` faylında da yalnız həmin ünvan var.

## V9 yenilikləri

- GitHub yükləməsindən sonra **5-ci slayd — layihənin qovluq görünüşü** əlavə edildi (File Manager tipli, 6 qovluq + README.md).
- **6-cı slayd — layihə fayllarının təyinatı** (6 əsas qovluq).
- **7-ci slayd — Generator qovluğunun açılışı**: `Cedvei_qurma.html` faylına iki dəfə klikləmək; Chrome/Edge-də açılır, XLSX üçün internet qeydi.
- Bütün slaydlar 26 kadra yenidən nömrələndi (səhifə nömrələri və yuxarı nişanlar).
- V8-in sualın çıxarılması və V7-nin cümlə-cümlə səsləndirmə, təmiz pauza və GitHub linki düzəlişləri saxlanılır.

## V8 yenilikləri

- 2-ci slaydda **“Dərs cədvəli nəyin əsasında qurulur?”** sual cümləsi səsdən və altyazıdan çıxarıldı.
- Səhnə artıq birbaşa cavabla başlayır: “Dərs cədvəli üç məlumat əsasında qurulur...”. Bu, təxminən 3,3 saniyə qazandırdı.
- Sonrakı bütün səhnə vaxtları və YouTube bölmələri buna uyğun sürüşdürüldü.
- V7-nin cümlə-cümlə səsləndirməsi, cümlə sonu yavaşlaması, təmiz 0,6 saniyəlik pauzaları və GitHub linki saxlanılır.

## V7 yenilikləri

- Bütün səslər **cümlə-cümlə yenidən sintez olunub**: hər cümlə ayrıca səsləndirildiyi üçün sonunda təbii ton düşməsi var.
- Hər cümlənin **son 3 sözü −12% yavaş templə** oxunur (qısa cümlədə bütün cümlə; qalanı −4%).
- Əvvəlki kəsmə klikləri aradan qaldırılıb: cümlə sonunda **8 ms yumşaq keçid**, sonra **0,6 saniyə tam sükut**. Səsin sonu sıfıra yumşaq enir, arasında heç bir qıqqıltı yoxdur.
- “07.08.2026-cı” tarixinin səhvən bölünməsi düzəldilib.
- V6-nın link və fayl-tur düzəlişləri saxlanılır.

## V6 yenilikləri

- Bütün 25 slaydın səsində **hər cümlədən sonra 0,6 saniyəlik pauza** əlavə edilib. Beləliklə hər bitmiş fikrin sonu aydın eşidilir.
- GitHub-dan yükləmə slaydında (04) tam ünvan böyük yazılıb: `https://github.com/Ttariyel-1954/Mekteb_ders_cedveli/tree/main`. Link video təsvirində, bu README-də və pleyerdə kopyalanabilir.
- V5-in bütün düzəlişləri saxlanılır: Python skriptləri fayl-turunda yoxdur; hər qovluq və 7 Excel faylı bir-bir, ayrı cümlələrlə təqdim olunur; tədris planı mənbəyi cədvəllərdən əvvəl gəlir.

## V5 yenilikləri

- Fayl-turundan **Python skriptləri və texniki köməkçi fayllar çıxarıldı**. Yalnız məktəb üçün lazım olan qovluqlar, Excel cədvəlləri və əsas təlimat faylı göstərilir.
- Hər qovluq və hər Excel faylı **ayrı-ayrı qısa cümlələrlə** təqdim olunur. Cümlələr arasında **0,8 saniyəlik sükut** var; bir fayl bitəndə növbəti fayl aydın şəkildə ayrılır.
- Tədris planı mənbəyi məktəb cədvəllərindən əvvəl gəlir: rəsmi link, 2 nömrəli əlavə (tədris Azərbaycan dilində), digər təyinatlı məktəblərin seçimi və cüzi dəyişikliklər.
- 7 Excel faylı **nömrələnmiş sətirlərlə bir-bir** göstərilir. Məktəb onları öz məlumatları ilə doldurub həmin qovluğa qoyur.
- V4-dəki 6% böyüdülmə, kadr nömrələnməsi, tək kişi səsi, ingiliscəyə yaxın texniki tələffüz və canlı kursor göstərilməsi saxlanılıb.

## Brauzerdə oynatma

Bu qovluqda Terminal açıb yazın:

```bash
cd "/Users/royatalibova/Məktəb_ERP_Yeni/video_telimati"
python3 oynatma_server.py
```

Sonra brauzerdə açın: **http://127.0.0.1:8766/oynatma.html**

- **▶ Videonu başlat** düyməsini basın.
- Brauzer səsli avtomatik oynatmanı bloklayırsa, video əvvəlcə səssiz başlayır — **“🔊 Səsi aç”** düyməsini basın.
- `python3 -m http.server` video üçün HTTP Range dəstəkləmir və Firefox-da videonun başlamasına mane ola bilər. Ona görə `oynatma_server.py` istifadə edin.

## Yükləmə

**YouTube (Unlisted):** https://youtu.be/OH8ndtfTiLo

Kanal: **Məktəb Dərs Cədvəli**. Video 21 dekabr 2026-da Unlisted (linklə əlçatan) kimi yayımlanıb. Başlıq, təsvir, 17 bölmə, 18 teq, Azərbaycanca altyazı və YouTube-un avtomatik thumbnail-i istifadə olunur.
