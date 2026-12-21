# Məktəb Dərs Cədvəli — video təlimat (v3)

Bu qovluqda tətbiqin video təlimatı, altyazısı, YouTube sənədləri və lokal oynatma səhifəsi var.

| Fayl | Nədir? |
|---|---|
| [Mekteb_Ders_Cedveli_video_telimati.mp4](Mekteb_Ders_Cedveli_video_telimati.mp4) | 1920×1080, 30 fps, 7:37 dəqiqə, tək Azərbaycanca kişi səsli video |
| [Mekteb_Ders_Cedveli_video_telimati.srt](Mekteb_Ders_Cedveli_video_telimati.srt) | YouTube altyazısı — 103 cue |
| [thumbnail.jpg](thumbnail.jpg) | 1280×720 thumbnail |
| [ssenari.md](ssenari.md) | Kadr-kadr danışıq mətni, vaxtlar və tələffüz lüğəti |
| [YouTube_metadatalari.md](YouTube_metadatalari.md) | Başlıq, təsvir, teqlər, bölmələr, yükləmə addımları |
| [oynatma.html](oynatma.html) | Brauzerdə böyük “▶ Videonu başlat” düyməsi ilə lokal pleyer |
| [oynatma_server.py](oynatma_server.py) | HTTP Range dəstəkli kiçik lokal server (video axtarışı üçün) |

## V3 yenilikləri

- **Bütün mətni eyni kişi səsi oxuyur:** `az-AZ-BabekNeural`. İki fərqli səs qarışığı yoxdur.
- Texniki adlar və fayl uzantıları səsin içində ingiliscəyə yaxın tələffüz edilir: Microsoft Excel, PDF, CSV, XLSX, HTML, GitHub, Google Chrome, Microsoft Edge, Python və s. Altyazıda və ekranda onların düzgün yazılışı qalır.
- Girişə **3 məlumat mənbəyi** əlavə olundu: tədris planı; müəllimlər haqqında məlumat; siniflər və sinif otaqları haqqında məlumat.
- Rəsmi mənbə göstərilir: **Azərbaycan Respublikası Elm və Təhsil Nazirliyinin 07.08.2026-cı il tarixli, 3-29/3-2-428F/2026 nömrəli əmrinə 2 nömrəli əlavə**.
- “Plan” əvəzinə hər yerdə **“tədris planı”** işlənir (səs, altyazı və əsas slayd yazıları).
- 10-cu kadrda kursorla **iki tənzimləmə** dəyişdirilir: Gündəlik dərs **7→6→7**; Axtarış cəhdi **10→12→10**.
- Video: H.264, 1920×1080, 30 fps; səs: AAC, 48 kHz, mono. Ölçü ≈18 MB.

## Brauzerdə oynatma

Bu qovluqda Terminal açıb yazın:

```bash
cd "/Users/royatalibova/Məktəb_ERP_Yeni/video_telimati"
python3 oynatma_server.py
```

Sonra brauzerdə açın: **http://127.0.0.1:8766/oynatma.html**

Səhifədə **▶ Videonu başlat** düyməsini basın. Brauzer səsli avtomatik oynatmanı bloklayırsa, video əvvəlcə səssiz başlayır — **“🔊 Səsi yandır”** düyməsini basın.

> `python3 -m http.server` video üçün HTTP Range dəstəkləmir və Firefox-da videonun başlamasına mane ola bilər. Ona görə `oynatma_server.py` istifadə edin.

## Yükləmə

YouTube linki hələ yoxdur — kanal sahibi yükləməlidir. Başlıq, təsvir, bölmələr, teqlər, `.srt` və thumbnail hazırdır. Yüklədikdən sonra linki bu README-yə və layihənin əsas README faylına əlavə edin.
