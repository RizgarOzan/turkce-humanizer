# Kaynaklar

Her kalıbın nereden geldiği. "Ölçülmüş" = hakemli ya da sayısal veriyle; "gözlem" = editör, yazar ya da kurum gözlemi; "aktarım" = İngilizce kılavuzdaki yapısal kalıbın Türkçeye uyarlanması (Vikipedi kılavuzu bu yapıların dilden bağımsız olduğunu söyler).

| Kalıp | Dayanak | Kaynak |
|---|---|---|
| §1 Sadece X değil, aynı zamanda Y | gözlem, edebî eleştiri | Barış Özkul, "Türkçenin yapay zekâyla imtihanı", [Birikim](https://birikimdergisi.com/haftalik/12521/turkcenin-yapay-zekayla-imtihani) |
| §2, §3, §5, §6, §7, §9, §14, §15, §17, §19, §24, §25 | aktarım | Vikipedi, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing); [blader/humanizer](https://github.com/blader/humanizer) |
| §4 Sahne kurma ve boş genel giriş | gözlem | Türkçe öğrenci ödevleri düzenleme deneyimi; Webtekno, ["Yapay zekâ yazısı nasıl anlaşılır"](https://www.webtekno.com/yapay-zeka-yazisi-nasil-anlasilir-h140455.html) (klişe cümleler) |
| §8 Uzun tire | gözlem, iki bağımsız kaynak | Özkul, [Birikim](https://birikimdergisi.com/haftalik/12521/turkcenin-yapay-zekayla-imtihani); [Diken](https://www.diken.com.tr/baris-ozkul-turkce-metinlerde-em-dash-yani-uzun-tire-isaretinin-ne-kadar-sik-kullanildigini-dusunelim/) |
| §10 -mektedir zinciri | gözlem | TÜBİTAK Bilim Genç, ["Bir metni ChatGPT'nin hazırladığı anlaşılabilir mi?"](https://bilimgenc.tubitak.gov.tr/makale/bir-metni-chatgptnin-hazirladigi-anlasilabilir-mi) (nesnel/genel üslup, duygu belirten noktalama azlığı) |
| §11 Paragraf başı bağlaç | gözlem | Webrazzi, [Vikipedi'nin YZ içerik politikası](https://webrazzi.com/2026/03/27/wikipedia-yapay-zeka-ile-yazilan-makaleleri-yasakladi/) ("bu nedenle", "örneğin" tekrarı); Özkul ("bu bağlamda", "bu noktada") |
| §12 Aşırı kullanılan sözcükler | gözlem | Özkul'un listesi ("çok katmanlı", "derinlemesine", "kritik", "dinamik", "çerçeve", "perspektif", "görünür kılmak", "altını çizmek", "alan açmak") + İngilizce listenin Türkçe karşılıkları |
| §13 Şişirilmiş önem | gözlem | DergiPark taramasında tekrarlanan "önemli bir rol oynamaktadır" kalıbı; aktarım |
| §16 Reklam dili ve çeviri kokusu | aktarım + gözlem | Vikipedi kılavuzu (reklam dili); çeviri kalıpları için doğrudan kaynak yok, üç gerçek örnekle eklendi |
| §18 Basit yüklemden kaçmak | aktarım | Vikipedi kılavuzu ("serves as, boasts") |
| §20 Süslü başlık | aktarım, TDK ile düzeltildi | Vikipedi kılavuzu; başlıkta büyük harf Türkçede kural olduğu için Title Case maddesi çıkarıldı ([TDK](https://tdk.gov.tr)) |
| §21 İngilizce noktalama | gözlem | Webtekno (bağlaç öncesi gereksiz virgül); TDK noktalama kuralları (ondalık virgül, "ve" öncesi virgül yok) |
| §22 Sohbet kalıntısı | gözlem, kurumsal | Webrazzi/Vikipedi politikası ("Umarım bu yardımcı olur!" kalıntısı); [Google konuşma tasarımı](https://developers.google.com/assistant/conversation-design/acknowledgements?hl=tr) ("Elbette", "Tamam" tekrarı) |
| §23 Bilgi sınırı ve tahmin | aktarım | Vikipedi kılavuzu |

## Ölçülmüş çalışmalar (kalıp vermeyen ama çerçeveyi destekleyen)

- DistilBERT-GCN hibrit modeli, Türkçe YZ metni tespitinde %98 doğruluk; özellikler: n-gram tekrarı, tip-token oranı, cümle uzunluğu varyansı. [Applied Sciences, doi:10.3390/app16147249](https://doi.org/10.3390/app16147249)
- İZÜ tezi: DergiPark özetleri üzerinde ChatGPT-4 / insan ayrımı, LSTM en başarılı. Hangi dilsel özelliğin ayırt edici olduğunu açıklamıyor. [İZÜ açık erişim](https://openaccess.izu.edu.tr/entities/publication/fbb35125-076b-4f20-90ba-c6bca9b285ca)
- Uluslararası dedektörler sondan eklemeli dillerde yüksek yanlış pozitif veriyor; bu yüzden skill "tek başına zayıf" ayrımını ve "birkaç belirti bir arada" kuralını koruyor.

## Bilinen boşluklar

- Türkçe Vikipedi'nin kendi "yapay zekâ yazımı belirtileri" sayfası yok (2026-09 itibarıyla). Böyle bir sayfa açılırsa bu liste onunla hizalanmalı.
- Çeviri kokan fiil kalıpları (§16) ve "Sevgili okuyucu" hitabı (§22) için yayımlanmış kaynak yok; gerçek örneklerle eklendi. Kaynak bulan PR açsın.
- Hiçbir kalıp için Türkçe derlemde ölçülmüş sıklık verisi yok. Sıklık ölçen bir çalışma bulunursa kalıplar yeniden sıralanabilir.
