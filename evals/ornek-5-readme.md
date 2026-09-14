# SaveKit — Unity İçin Kapsamlı Kayıt Sistemi 🚀

SaveKit, Unity projeleriniz için sadece bir kayıt aracı değil, aynı zamanda oyun verilerinizi yönetmenin güçlü ve esnek bir yoludur. Bu kütüphane, geliştiricilere sorunsuz bir deneyim sunmaktadır.

## ✨ Özellikler

- **Hızlı:** Kayıt işlemleri önemli ölçüde hızlandırılmıştır.
- **Güvenli:** Veriler AES ile şifrelenmektedir.
- **Esnek:** JSON ve binary formatları desteklenmektedir.

## Kurulum

Package Manager'da **Add package from git URL** seçeneğini kullanarak aşağıdaki adresi ekleyin:

```
https://github.com/ornek/savekit.git#v2.1.0
```

## Kullanım

Kayıt işlemi için `SaveKit.Save()` metodu kullanılmaktadır. Bu metot, verilen nesneyi seçilen formatta diske yazar — ve bu işlem ana thread'i bloklamaz.

```csharp
var data = new PlayerData { Level = 12, Gold = 450 };
await SaveKit.Save("slot1", data);
var loaded = await SaveKit.Load<PlayerData>("slot1");
```

Bu bağlamda, `SaveKit.Load<T>()` metodu da aynı şekilde asenkron çalışmaktadır. Sonuç olarak, SaveKit ile kayıt sistemi kurmak artık çocuk oyuncağı!

Umarım bu kütüphane projelerinizde işinize yarar. Herhangi bir sorunuz olursa issue açmaktan çekinmeyin! 😊
