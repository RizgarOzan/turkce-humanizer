# Ajanlar için rehber

Bu dosya, Türkçe Humanizer'ı paketini ya da promptunu bozmadan nasıl değiştireceğini anlatır.

## Depoda ne var

Türkçe Humanizer, Markdown ile yazılmış bir ajan skill'idir. `SKILL.md` ajanların okuduğu prompttur. Derleme adımı yoktur.

Skill'i taşınabilir tut. Onu bir iki ajan aracına bağlayan talimat yazma.

## Önemli dosyalar

- `SKILL.md`: kaynak gerçek ve deponun tek skill dosyası. Taşınabilir YAML üstbilgi, Türkçe YZ metninin neden böyle ses verdiğinin açıklaması ve beş bölümde güç sırasına göre numaralanmış kalıplar.
- `README.md`: kurulum, kullanım, kalıp tabloları ve sürüm geçmişi.
- `CONTRIBUTING.md`: katkı kuralları; insanlar için yazıldı, sen de uy.
- `KAYNAKLAR.md`: her kalıbın dayanağı.
- `.claude-plugin/plugin.json` ve `marketplace.json`: Claude eklenti tanımı; skill yükleyicisini kökteki `SKILL.md`'ye yönlendirir.
- `agents/openai.yaml`: OpenAI uyumlu ajanlar için görünen ad ve varsayılan prompt.
- `scripts/validate-package.py`: paket dosyalarını ve paylaşılan değerleri denetler.
- `scripts/test-patterns.py`: her kalıbın Önce/Sonra örneklerini belirti listesine karşı denetler.
- `evals/ayrim/olcum.py`: tarayıcının ayrım gücünü ölçer (insan Türkçesinde yanlış alarm, yapay Türkçede tespit).
- `scripts/tara.py`: bir metinde belirti ifadelerini model olmadan arar.
- `scripts/tr.py`: SKILL.md ayrıştırıcı ve Türkçe küçük harf yardımcıları; diğer iki betik bunu kullanır.

## Değişiklik kuralları

`SKILL.md` ile `README.md`'yi eşzamanlı tut.

- **Kalıplar:** 1'den başlayıp boşluksuz numaralanır, en güçlü ve en sık olan önce. Yeni bir belirti ancak hiçbir mevcut kalıp onu kapsamıyorsa yeni kalıp olur; önce mevcut bir kalıba katmayı dene. Kalıp ekler, siler ya da yeniden numaralarsan README tablolarını, `## N kalıp` başlığını ve bütün `§` atıflarını güncelle. Doğrulayıcı sayıyı başlıklardan türetir.
- **Belirti satırı:** `**Belirti:**` ile başlar, ifadeler `;` ile ayrılır. Ek kalıpları başa tireyle (`-mektedir`), noktalama kalıpları olduğu gibi (`, ve `), joker `…` ile, yalnızca paragraf başında aranacaklar `^` çapasıyla (`^Bu bağlamda`) yazılır. Yapısal kalıplarda (üçleme, tekrar eden başlangıç) Belirti satırı olmayabilir.
- **Zayıf belirti satırı:** İsteğe bağlı `**Zayıf belirti:**` satırı, Türkçenin resmî kaydında bir insan yazdığında da çıkan ifadeleri taşır. `counted()` bunları ancak yanlarında güçlü bir belirti varsa ya da üç ayrı kalıptan altı tane varsa sayar. Kalıbın tamamı zayıfsa bunun yerine Sorun satırına *Tek başına zayıf.* yaz.
- **Örnekler:** `**Önce:**`/`**Sonra:**` satırlarını `>` alıntı satırları izler; sayıları eşit olmalı. Önce en az bir belirti içerir, Sonra hiçbirini içermez ve tire barındırmaz. `test-patterns.py` bunu denetler.
- **Türkçe kural belirti değildir:** başlıkta büyük harf ve kıvrık tırnak TDK kuralıdır; İngilizce kılavuzdan bu maddeleri taşıma.
- **Sürüm:** `SKILL.md` `metadata.version`, README'nin ilk sürüm kaydı ve `plugin.json` aynı sürümü taşır. Skill'e üst düzey `version` alanı ekleme.
- **Uyumluluk:** kurulum ve kullanım talimatlarını ajanlar arasında yansız tut. Claude Code, OpenCode, Codex adları örnektir, sınır değildir.
- **Geçmiş:** davranış değiştiren her değişiklik için README'ye kısa sürüm notu ekle.
- **Denetim:** yayımlamadan önce `python scripts/validate-package.py`, `python scripts/test-patterns.py`, `npx skills add . --list` ve `claude plugin validate --strict .` çalıştır.

## Yazım üslubu

Kod yorumlarında, promptta, belgelerde ve doğrulama mesajlarında düz dil kullan.

- Ana noktayla başla.
- Yaygın sözcükler ve etken çatı.
- Kısa cümle, kısa paragraf.
- Aynı şey için tek terim.
- Gereklilik için "olmalı" / "zorunlu".
- Okura yardım ediyorsa başlık, liste, tablo.
- Tekrar eden ve gereksiz sözcükleri at.
- Kısaltmaları sınırla, teknik terimi açıkla.
- Tam tanımlayıcıları, komutları, yolları, şema alanlarını, alıntıları, gözetilen ifadeleri ve davranış taşıyan örnekleri koru.
- Teknik anlamı tam koru.
- Skill'in kendi kalıplarını kendi belgelerinde kullanma. `python scripts/tara.py README.md` yalnızca kalıp tablolarındaki alıntıları göstermeli, düzyazıdan bulgu çıkmamalı.

## Skill'i düzenlerken

- YAML üstbilgiyi geçerli tut.
- Üstbilginin altındaki promptu ürün olarak gör.
- Bir istisna ya da tekrar eden açıklama yerine kısa, açık bir talimatı tercih et.
