# Ayrım testi: yanlış alarm ve kaçırma

`evals/` altındaki 15 senaryo skill'in **yeniden yazma** kalitesini ölçer. Bu klasör
başka bir şeyi ölçer: `scripts/tara.py`'nin **ayrım gücünü**. İki soru var.

1. **Yanlış alarm.** Tarayıcı, insan yazısı Türkçeye "yapay zekâ" damgası vuruyor mu?
   Asıl risk edebî metinde değil, resmî kayıttadır: mevzuat, tez, denetim raporu ve
   kurumsal tanıtım metni "-mektedir", "bulunmaktadır", "yer almaktadır", "bu kapsamda"
   ifadelerini bir insan yazdığında da doğal olarak kullanır.
2. **Kaçırma.** Tarayıcı, güncel modellerin yazdığı Türkçeyi yakalıyor mu? Kalıp listesi
   ağırlıklı olarak resmî/akademik YZ kaydına göre kurulmuş; "-yor" kipinde, kısa
   cümleli, modern bir YZ metni listeye takılmayabilir.

## Korpus

Dört set, 29 metin:

| klasör | ne | n |
|---|---|---|
| `korpus/insan` | olağan kayıtta insan Türkçesi (haber, forum, blog, tarif, teknik doküman) | 10 |
| `korpus/insan-zor` | taranan ifadeleri doğal olarak kullanan insan Türkçesi (mevzuat, tez, tanıtım, rapor) | 6 |
| `korpus/yapay` | klasik YZ Türkçesi (-mektedir yığını, şişirme, sohbet artığı) | 10 |
| `korpus/yapay-zor` | modern/kaçamak YZ Türkçesi (-yor kipi, kısa cümle, listedeki ifadelerden kaçınan) | 3 |

**Sınır.** Metinler bu test için elle yazıldı; dışarıdan toplanmış gerçek bir korpus
değil. Yani mutlak oran değil, yön verir. Gerçek metinlerle değiştirildiğinde sayılar
oynayacaktır; `olcum.py` aynı kalır.

## Çalıştırma

```bash
python evals/ayrim/olcum.py            # özet
python evals/ayrim/olcum.py --ayrinti  # dosya dosya bulgular
```

## Ölçümler

### 15 Eylül 2026, v1.2.0 (kalibrasyon sonrası)

| set | n | işaretlenen | ort. bulgu | ort./100 kelime |
|---|---|---|---|---|
| İnsan — olağan kayıt | 10 | 0/10 | 0,0 | 0,0 |
| İnsan — resmî/ağır kayıt | 6 | 0/6 | 0,0 | 0,0 |
| Yapay — klasik YZ Türkçesi | 10 | 10/10 | 11,0 | 15,5 |
| Yapay — modern/kaçamak | 3 | 3/3 | 4,3 | 8,0 |

Eşik analizi: k = 3'e kadar 13/13 doğru tespit, 0/16 yanlış alarm.

Kalibrasyon bu korpusa bakılarak yapıldığı için aşırı uyum riski var. Held-out
denetimi `evals/` altındaki 15 örnek metinle yapıldı (düzeltme tasarlanırken
kullanılmadılar): 14 yapay metnin hepsi işaretlendi, tek insan metni
(`ornek-4-insan.md`, Ömer Seyfettin) 0 bulgu aldı.

### Gerileme denetimi

Kalibrasyon hiçbir tespiti feda etmedi. v1.1.0 ile v1.2.0 aynı 29 metin ve 15
eval örneği üzerinde karşılaştırıldı:

- Belirti listesinden **hiçbir ifade çıkarılmadı**; 271 ifadeden 293'e çıkıldı.
  Zayıf işaretlenenler de SKILL.md'de duruyor, yalnızca ayrı bir satırda; skill'i
  okuyan model hepsini görmeye devam ediyor.
- **Hiçbir yapay metin tek bir bulgu bile kaybetmedi**; 25 metnin 14'ünde bulgu
  arttı, kalanında aynı kaldı.
- İnsan metinlerinde işaretlenen dosya sayısı 5'ten 0'a düştü.

### 15 Eylül 2026, v1.1.0 (kalibrasyon öncesi)

| set | n | işaretlenen | ort. bulgu | ort./100 kelime |
|---|---|---|---|---|
| İnsan — olağan kayıt | 10 | 0/10 | 0,0 | 0,0 |
| İnsan — resmî/ağır kayıt | 6 | 5/6 | 2,7 | 4,7 |
| Yapay — klasik YZ Türkçesi | 10 | 10/10 | 10,3 | 14,5 |
| Yapay — modern/kaçamak | 3 | 2/3 | 1,3 | 2,4 |

İki zayıf nokta çıkmıştı, ikisi de v1.2.0'da kapatıldı:

- **Resmî kayıtta yanlış alarm.** Elle yazılmış bir otel tanıtımı ve bir denetim
  raporu beşer bulgu alıyordu — orta seviye bir yapay metinle aynı. Sebep, §16
  ("-e sahiptir") ve §18 ("bulunmaktadır", "yer almaktadır") kalıplarının tek
  başına güçlü sayılması, bir de §11'in cümle içindeki "ayrıca"yı paragraf başı
  bağlacı sanmasıydı. Çözüm: `**Zayıf belirti:**` satırı, `^` çapası ve zayıf
  belirtinin ancak yığında sayılması.
- **Modern YZ Türkçesini kaçırma.** `korpus/yapay-zor/02-kacamak.txt` sıfır bulgu
  alıyordu. Kalıp listesi resmî YZ kaydına ayarlıydı; "-yor" kipinde yazan güncel
  modeller listeye takılmıyordu. Çözüm: §2, §3, §4, §13, §16, §17 ve §18'e
  "-yor" kipindeki karşılıklar eklendi.
