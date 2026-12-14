# Hazır cədvəl

Bu qovluq generatorun çıxışı üçündür:

```
Hazır_cədvəl/<məktəb_adı>/
├── Dərs_cədvəli.xlsx
├── Dərs_cədvəli.csv
├── hesabat.json
└── README.md
```

Hazır seed saxlanılmır; çünki məktəb planı 2 nömrəli əlavə ilə
tam uyğunlaşdırılıb və cədvəl hər məktəb üçün yenidən yaradılır.

```bash
python3 Generator/cedvel_yarat.py --ad "Məktəb adı" --yeniden
```
