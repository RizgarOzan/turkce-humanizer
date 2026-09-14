# Katkı rehberi

Bu depo bir Markdown dosyasından ibaret; katkı için Python bilmene gerek yok. En değerli üç katkı türü:

1. **Eksik belirti ifadesi.** Bir kalıbın "Belirti" satırına Türkçe metinde sık gördüğün ama listede olmayan bir ifade ekle. Tek satırlık PR.
2. **Daha iyi örnek.** Bir kalıbın Önce/Sonra çiftini gerçek hayattan daha inandırıcı bir örnekle değiştir ya da ikinci bir çift ekle.
3. **Yeni kalıp.** Hiçbir mevcut kalıbın kapsamadığı bir belirti. Önce bir issue aç; "yeni kalıp" şablonu ne gerektiğini sorar.

## Kurallar

- **Türkçe düzyazı.** Depo dili Türkçe. Yorumlar, commit mesajları ve PR açıklamaları Türkçe ya da İngilizce olabilir.
- **Uydurma yok.** Bir kalıbı eklemek için ya bir kaynak (yazı, araştırma, Vikipedi tartışması) ya da en az üç gerçek örnek gerekir. Kaynağı `KAYNAKLAR.md`'ye ekle.
- **Türkçede kural olan şey belirti değildir.** Başlıkta büyük harf, kıvrık tırnak, resmî kayıtta tek "-mektedir" gibi TDK kurallarına uyan kullanımlar kalıp olamaz. Emin değilsen [TDK Yazım Kılavuzu](https://tdk.gov.tr) ile karşılaştır.
- **Örnek biçimi sabit.** Her kalıpta `**Önce:**` ve `**Sonra:**` satırlarını `>` ile başlayan alıntı satırları izler. Önce örneği kalıbın en az bir belirti ifadesini içermeli; Sonra örneği hiçbirini içermemeli ve uzun tire barındırmamalı. `python scripts/test-patterns.py` bunu denetler.
- **Belirti satırı `;` ile ayrılır.** Ekler için başa tire koy (`-mektedir`), noktalama kalıpları olduğu gibi yazılır (`, ve `). `…` joker olarak 40 karaktere kadar boşluk bırakır (`sadece … değil`).
- **Numaralar boşluksuz.** Yeni kalıp eklersen sonrakileri yeniden numarala; README tablolarını, `## N kalıp` başlığını ve bütün `§` atıflarını güncelle. `python scripts/validate-package.py` tutarsızlığı yakalar.
- **SKILL.md 400 satırı geçmez.** Uzuyorsa bir kalıbı başka bir kalıba katmayı düşün.
- **Sürüm.** Davranış değiştiren her PR `SKILL.md` (`metadata.version`), `README.md` (sürüm geçmişi) ve `.claude-plugin/plugin.json` sürümünü birlikte artırır. Yalnızca örnek ya da ifade ekleyen PR'da sürüm değişmez; bakımcı toplu artırır.

## Deneme metinleri

`evals/` altında üç yapay zekâ kokulu örnek var (ödev, blog, tanıtım). Bir kalıbı değiştirdiysen skill'i bu metinlerde çalıştırıp `python scripts/tara.py` ile önce/sonra bulgu sayısını karşılaştır. İlk sürümde ölçüm: skill'li yeniden yazımlarda kalan bulgu 0–1, skill'siz 1–2; skill'siz yazımların üçü de metne olmayan olgu ekledi (pandemi, kayıt izleme, kaya oda), skill'liler eklemedi.

## Göndermeden önce

```bash
python scripts/validate-package.py
python scripts/test-patterns.py
```

CI aynı iki komutu, ayrıca `npx skills add . --list` ve `claude plugin validate --strict .` komutlarını çalıştırır.

## Yapay zekâ ile hazırlanan katkılar

Serbest, ama gönderen kişi okumuş ve savunabiliyor olmalı. Skill'in kendisi yapay zekâ metnini temizlemek için yazıldığından, PR açıklamasında §22'deki sohbet artıklarını görürsek ironi yapmadan geri gönderiyoruz.
