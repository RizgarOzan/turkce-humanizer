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
- **Belirti satırı `;` ile ayrılır.** Ekler için başa tire koy (`-mektedir`), noktalama kalıpları olduğu gibi yazılır (`, ve `). `…` joker aynı cümle içinde en fazla dört sözcüğün yerini tutar (`sadece … değil`). `^` ile başlayan ifade yalnızca cümle başında aranır (`^Bu bağlamda`): satır başı ya da bir önceki cümlenin noktalamasından sonra.
- **Olağan resmî Türkçe `**Zayıf belirti:**` satırına gider.** Bir ifade mevzuatta, tezde ya da denetim raporunda bir insan yazdığında da çıkıyorsa (`kapsamında`, `bulunmaktadır`, `-e sahiptir`) onu `**Belirti:**` yerine `**Zayıf belirti:**` satırına koy. Zayıf belirti ancak yanında güçlü bir belirti varsa ya da üç ayrı kalıptan altı tane varsa sayılır.
- **Yeni ifadeyi iki sette birden dene.** `python evals/ayrim/olcum.py` çalıştır: insan setlerinde işaretlenen dosya sayısı artmamalı. Ayrıca `tara.py` ile `evals/ornek-4-insan.md` üzerinde dene; kamu malı bir öykü parçasında bulgu çıkarmamalı.
- **Numaralar boşluksuz.** Yeni kalıp eklersen sonrakileri yeniden numarala; README tablolarını, `## N kalıp` başlığını ve bütün `§` atıflarını güncelle. `python scripts/validate-package.py` tutarsızlığı yakalar.
- **SKILL.md 400 satırı geçmez.** Uzuyorsa bir kalıbı başka bir kalıba katmayı düşün.
- **Sürüm.** Davranış değiştiren her PR `SKILL.md` (`metadata.version`), `README.md` (sürüm geçmişi) ve `.claude-plugin/plugin.json` sürümünü birlikte artırır. Yalnızca örnek ya da ifade ekleyen PR'da sürüm değişmez; bakımcı toplu artırır.

## Değerlendirme seti

`evals/` altında 15 senaryo var: ödev, blog, tanıtım, kamu malı bir insan metni (dokunulmamalı), kod bloklu README, ses örnekli metin, resmî e-posta, LinkedIn gönderisi, edilgen çatılı makale özeti, istem enjeksiyonu, TÜBİTAK başvuru özeti, ürün açıklaması, tez önsözü, basın bülteni ve yüksek lisans niyet mektubu. `evals/evals.json` her senaryonun kullanıcı isteğini, makine denetimlerini (olgu korunmuş mu, kod blokları aynı mı, tara.py bulgusu kaç) ve model puanlayıcı beklentilerini tutar.

SKILL.md'de davranış değiştiren bir düzenleme yaptıysan:

1. Skill'i bu senaryolarda çalıştır ve her koşunun son metnini `<iterasyon>/eval-<ad>/with_skill/run-1/outputs/son.md` yoluna koy (skill'siz karşılaştırma için `without_skill`).
2. `python evals/grade.py <iterasyon>` makine denetimlerini koşar ve her koşuya `grading.json` yazar.
3. Asıl ölçü kör karşılaştırmadır: skill'li ve skill'siz çıktıyı A/B diye karıştırıp bir modele hangisinin yazıldığını söylemeden puanlat. Makine denetimleri iki tarafı da neredeyse hep geçirir; farkı kör puanlayıcı görür.

PR'da yalnızca örnek ya da ifade ekliyorsan bu adımlar gerekmez; `test-patterns.py` yeter.

## Göndermeden önce

```bash
python scripts/validate-package.py
python scripts/test-patterns.py
```

CI aynı iki komutu, ayrıca `npx skills add . --list` ve `claude plugin validate --strict .` komutlarını çalıştırır.

## Yapay zekâ ile hazırlanan katkılar

Serbest, ama gönderen kişi okumuş ve savunabiliyor olmalı. Skill'in kendisi yapay zekâ metnini temizlemek için yazıldığından, PR açıklamasında §22'deki sohbet artıklarını görürsek ironi yapmadan geri gönderiyoruz.
