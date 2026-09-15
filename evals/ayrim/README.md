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

## 15 Eylül 2026 ölçümü (v1.1.0)

| set | n | işaretlenen | ort. bulgu | ort./100 kelime |
|---|---|---|---|---|
| İnsan — olağan kayıt | 10 | 0/10 | 0,0 | 0,0 |
| İnsan — resmî/ağır kayıt | 6 | 5/6 | 2,7 | 4,7 |
| Yapay — klasik YZ Türkçesi | 10 | 10/10 | 10,3 | 14,5 |
| Yapay — modern/kaçamak | 3 | 2/3 | 1,3 | 2,4 |

Eşik analizi ("sayılan bulgu ≥ k ise yapay de"):

| k | doğru tespit | yanlış alarm |
|---|---|---|
| 1 | 12/13 | 5/16 |
| 3 | 11/13 | 3/16 |
| 6 | 10/13 | 0/16 |

**Okunuşu.** Olağan kayıtta yanlış alarm yok ve klasik YZ Türkçesi tam yakalanıyor;
bulgu yoğunluğu arada beş kat fark veriyor. İki zayıf nokta var:

- **Resmî kayıtta yanlış alarm.** Elle yazılmış bir otel tanıtımı ve bir denetim raporu
  beşer bulgu alıyor — orta seviye bir YZ metniyle aynı. Sebep, §18 ("bulunmaktadır",
  "yer almaktadır") ve §16 ("-e sahiptir") kalıplarının *tek başına güçlü* sayılması.
  SKILL.md'nin "Ne zaman dokunulmaz" bölümü §10 ve §11 için "belirti, yığındır" diyor
  ama §18 ve §16 bu korumanın dışında. Tarayıcı bir kanıt değil, bakılacak yer listesi
  olduğu için bu skill'in kendi kararını bozmuyor; ancak `grade.py`'nin `max_findings`
  denetimi bu gürültüyü aynen devralıyor.
- **Modern YZ Türkçesini kaçırma.** `korpus/yapay-zor/02-kacamak.txt` sıfır bulgu
  alıyor, `03-modern-yz.txt` bir bulgu. Kalıp listesi resmî YZ kaydına göre ayarlı;
  "-yor" kipinde yazan güncel modeller listeye takılmıyor. Skill'in kendisi (SKILL.md'yi
  okuyan model) bu metinleri temizleyebiliyor, `tara.py` göremiyor.
