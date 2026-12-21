# Məktəb Dərs Cədvəli — video təlimat (v4)

Bu qovluqda tətbiqin video təlimatı, altyazısı, YouTube sənədləri və lokal oynatma səhifəsi var.

| Fayl | Nədir? |
|---|---|
| [Mekteb_Ders_Cedveli_video_telimati.mp4](Mekteb_Ders_Cedveli_video_telimati.mp4) | 1920×1080, 30 fps, 10:41 dəqiqə, tək Azərbaycanca kişi səsli video, 25 kadr |
| [Mekteb_Ders_Cedveli_video_telimati.srt](Mekteb_Ders_Cedveli_video_telimati.srt) | YouTube altyazısı — 142 cue |
| [thumbnail.jpg](thumbnail.jpg) | 1280×720 thumbnail |
| [ssenari.md](ssenari.md) | Kadr-kadr danışıq mətni, vaxtlar və tələffüz lüğəti |
| [YouTube_metadatalari.md](YouTube_metadatalari.md) | Başlıq, təsvir, teqlər, 15 bölmə, yükləmə addımları |
| [oynatma.html](oynatma.html) | Brauzerdə “▶ Videonu başlat” / “🔊 Səsi aç” düymələri olan lokal pleyer |
| [oynatma_server.py](oynatma_server.py) | HTTP Range dəstəkli kiçik lokal server (video axtarışı üçün) |

## V4 yenilikləri

- GitHub-dan endirib stolun üstünə qoyduqdan sonra layihənin içindəki **6 qovluq və əsas fayllar bir-bir izah olunur** (6–8-ci kadrlar):
  - `Generator`, `Gələn_EXSEL`, `Tədris_planları`, `Hazır_cədvəl`, `Sənədlər`, `video_telimati`;
  - `Cedvei_qurma.html`, `Cedveller.html`, `index.html`, Python skriptləri, `cedvel_qaydalari.json`, README-lər.
- **Rəsmi tədris planı linki** əlavə olunur: 2026–2027-ci tədris ili üçün Təhsil Nazirliyinin nümunəvi tədris planları. Qeyd olunur ki, istifadə olunan tədris planı **Nazirliyin rəsmi əmrinin 2 nömrəli əlavəsidir (tədris Azərbaycan dilində)**.
- **Digər təyinatlı məktəblər** öz cədvəlləri üçün uyğun tədris planları seçməlidirlər; bəzən məktəblər nümunəvi planlara cüzi dəyişikliklər edirlər.
- Excel fayllarında **sütun adlarına toxunmamaq**, **süni nümunə məlumatlarını tamamilə öz məlumatları ilə əvəz etmək** vurğulanır.
- **Müəllimlərin telefon nömrələri identifikasiya üçün lazımdır** — onları silməmək lazımdır.
- Proqram və Excel ekranları **6% böyüdülüb**; səhifə nömrələri yeni 25 kadra uyğunlaşdırılıb.
- Pleyerdə **“Səsi yandır” adı “Səsi aç”** ilə əvəz olunub.
- Tək kişi səsi, ingiliscəyə yaxın texniki tələffüz, “tədris planı” terminologiyası və canlı kursor göstərilməsi saxlanılıb (Gündəlik dərs 7→6→7, Axtarış cəhdi 10→12→10).

## Brauzerdə oynatma

Bu qovluqda Terminal açıb yazın:

```bash
cd "/Users/royatalibova/Məktəb_ERP_Yeni/video_telimati"
python3 oynatma_server.py
```

Sonra brauzerdə açın: **http://127.0.0.1:8766/oynatma.html**

- **▶ Videonu başlat** düyməsini basın.
- Brauzer səsli avtomatik oynatmanı bloklayırsa, video əvvəlcə səssiz başlayır − **“🔊 Səsi aç”** düyməsini basın.
- `python3 -m http.server` video üçün HTTP Range dəstəkləmir və Firefox-da videonun başlamasına mane ola bilər. Ona görə `oynatma_server.py` istifadə edin.

## Yükləmə

YouTube linki hələ yoxdur — kanal sahibi yükləməlidir. Başlıq, təsvir, bölmələr, teqlər, `.srt` və thumbnail hazırdır. Yüklədikdən sonra linki bu README-yə və layihənin əsas README faylına əlavə edin.
