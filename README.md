# Siber Güvenlik Portfolyosu

Güvenlik analizini ve güvenli yazılım geliştirme pratiğini gösteren sekiz küçük çalışma. İçerik; çalışan, çevrimdışı Python araçlarıyla birlikte denetim ve raporlama şablonlarını da kapsar. Şablon olan çalışmalar tamamlanmış ürün gibi sunulmamıştır.

## Projeler

| Klasör | Çalışma | İçerik |
|---|---|---|
| `01-ev-agi-denetimi` | Ev ağı denetimi | Kapsam formu, güvenlik kontrol listesi ve bulgu şablonu |
| `02-phishing-analizi` | Phishing e-posta triyajı | EML/metin içeriğini çevrimdışı inceleyen Python aracı |
| `03-log-analizi` | Log analizi | Yerel CSV içindeki başarısız girişleri sayan araç ve sentetik örnek |
| `04-guvenli-dosya-yukleme` | Güvenli dosya yükleme | Yalnızca loopback'te çalışan Flask eğitim demosu |
| `05-owasp-lab` | Web güvenliği laboratuvarı | İzole eğitim ortamı için plan ve rapor şablonu |
| `06-mini-siem` | Mini SIEM | Örnek olayları özetleyen yerel Python başlangıcı |
| `07-tehdit-modelleme` | STRIDE | Tehdit modelleme çalışma sayfası |
| `08-ctf-notlari` | CTF notları | İzinli laboratuvarlar için çözüm yazısı şablonu |

## Başlangıç

Python 3.10 veya üstü önerilir. Komutları ilgili proje klasöründe çalıştır:

```powershell
# Phishing içeriğini dosyadan oku; URL'leri açmaz
python analyzer.py message.eml

# Örnek CSV'yi analiz et
python analyze.py sample.csv --threshold 3

# Güvenli yükleme demosu; Flask gerekir
python -m pip install -r requirements.txt
python app.py
# Tarayıcı: http://127.0.0.1:5000

# Mini SIEM örnek özeti
python dashboard.py
```

Her klasörde kendi README'si vardır. Ev ağı, OWASP laboratuvarı ve STRIDE klasörleri şu an çalışma/raporlama şablonlarıdır.

## Güvenli kullanım ve sınırlamalar

Araçları yalnızca kendi cihazlarında, izole yerel laboratuvarda veya yazılı izin alınmış sistemlerde kullan. Phishing aracı URL indirmez ve DNS sorgusu yapmaz. Log/SIEM örnek verisi sentetiktir. Dosya yükleme demosu yalnızca `127.0.0.1` üzerinde çalışır ve üretim için hazır değildir; uzantı kontrolü zararlı içerik taraması yerine geçmez. Heuristik uyarılar kesin tehdit hükmü değildir.

Gerçek e-posta, günlük, ekran görüntüsü, IP/MAC adresi, kullanıcı adı, parola, anahtar veya CTF flag'ini depoya ekleme. `.eml`, loglar, yüklenen dosyalar ve yerel ortam dosyaları `.gitignore` ile dışarıda tutulur.
