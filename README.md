# 🔬 Mikrop Dedektifi

**7–12 yaş çocuklar için Türkçe, oyunlaştırılmış mikrop ve korunma eğitimi oyunu.**

Çocuklar 18 sevimli mikrop karakteriyle tanışır, onlara dokununca karakterler çizgi film gibi hareket edip konuşur. Oyunun iki ana mesajı var: **"Her mikrop kötü değildir"** ve **"Mikroplardan korunmanın kolay yolları var."**

### ▶️ [Hemen oyna: bsansarci.github.io/mikrop-dedektifi](https://bsansarci.github.io/mikrop-dedektifi/)

Kurulum gerekmez; telefonda, tablette ve bilgisayarda tarayıcıdan çalışır.

![Mikroplar ekranı](docs/mikroplar.jpg)

---

## Neler var?

| Bölüm | İçerik |
|---|---|
| 🔬 **Mikroplar** | 18 eklemli karakter (virüs, bakteri, mantar, parazit). Dokununca her biri kendine özgü bir hareket yapar ve korunma ipucu veren bir konuşma balonu açar. Sabun ile ovalama, Dans partisi ve Hepsi sahnede modları var. |
| 🛡️ **Korunma Kalkanları** | 11 alışkanlık kartı (el yıkama, dirseğe hapşırma, aşı, eşyanı paylaşmama…), **Kalkanı Seç** senaryo oyunu ve meyve-sebzelerin vitaminlerini anlatan **Gökkuşağı Tabağı**. |
| 🧼 **El Yıkama Görevi** | 6 adımlı, en az 20 saniyelik el yıkama oyunu. Her adımda ellerin ilgili bölgesi parlar; sonunda hangi adımda mikrop kaldığı gösterilir. |
| 🏆 **Yarışma** | 8 soruluk turlar: mikrop türü, dost mu düşman mı, hangi kalkan işe yarar… |
| 📋 **Karnem** | XP, 6 seviye, günlük görevler, 17 rozet ve koleksiyon ilerlemesi. |

![Konuşma balonu](docs/konusma-balonu.jpg)
![Korunma Kalkanları](docs/kalkanlar.jpg)
![El Yıkama Görevi](docs/el-yikama.jpg)

## Özellikler

- **Tamamen Türkçe**, "sen" diliyle, çocuk dostu metinler. Küçük okurlar için **kısa metin modu** var.
- **Sesli okuma**: Konuşma balonları ve kartlar tarayıcının Türkçe sesiyle okunur; ses efektleri de vardır.
- **Erişilebilir**: Klavyeyle oynanabilir, 44 piksellik dokunma alanları, "hareketi azalt" ayarına uyum.
- **Gizlilik dostu**: Hiçbir kişisel veri toplanmaz. İlerleme yalnızca o tarayıcıda (localStorage) saklanır; sunucu, hesap ya da çerez yoktur.
- **Bağımlılık yok**: Tek bir `index.html` dosyası. Bütün çizimler kodla yapılmış SVG; dışarıdan yalnızca Google Fonts yüklenir.

## Kendi bilgisayarında çalıştırma

`index.html` dosyasını indirip çift tıklaman yeterli. İstersen yerel bir sunucuyla da açabilirsin:

```bash
git clone https://github.com/bsansarci/mikrop-dedektifi.git
cd mikrop-dedektifi
python3 -m http.server 8000
# Tarayıcıda: http://localhost:8000
```

## Dosyalar

```
index.html            Oyunun tamamı (HTML + CSS + JavaScript)
araclar/ses_uret.py   İsteğe bağlı: seslendirmeleri Türkçe kadın sesiyle mp3 olarak üretir
docs/                 README ekran görüntüleri
```

### İsteğe bağlı: hazır ses dosyaları

`araclar/ses_uret.py`, oyundaki 46 metni Microsoft'un "Emel" Türkçe sinir ağı sesiyle mp3'e çevirir. Ücretsizdir ama Microsoft'un resmî olmayan bir erişimini (`edge-tts`) kullanır, ileride çalışmayabilir.

```bash
pip install edge-tts
python araclar/ses_uret.py   # audio/ klasörünü oluşturur
```

Dosyalar oluştuktan sonra `index.html` içindeki `HAS_AUDIO` değerini `true` yapıp `audio/` klasörünü depoya eklemen yeterli.

## İçerik ve doğruluk

Bilgiler bir çocuk doktoru, bir mikrobiyolog ve bir eğitimci gözüyle gözden geçirildi ve CDC, Sağlık Bakanlığı ve hakemli kaynaklarla karşılaştırıldı. Çocuk diline uyarlandıkları için kısaltılmıştır.

> **Not:** Bu oyun bir farkındalık oyunudur, **tıbbi tavsiye yerine geçmez**. Aşı takvimi ve hastalık belirtileri için aile hekiminize danışın. Karakterler konuşup şakalaşsa da gerçek mikroplar düşünmez ve kimseye bilerek zarar vermez; kişileştirme yalnızca hatırlamayı kolaylaştırmak içindir.

## Katkı

Hata bildirmek ya da öneride bulunmak için [Issues](https://github.com/bsansarci/mikrop-dedektifi/issues) bölümünü kullanabilirsin.

## Teşekkür

Fikir, [@thebuggeddev](https://x.com/thebuggeddev)'in mikrop karakterleri paylaşımından ilham aldı. Karakterler, içerik ve oyun mekanikleri bu proje için baştan tasarlandı.

---

Hazırlayan: **Bahadır Sansarcı** · [LinkedIn](https://linkedin.com/in/bahadirsansarci)
