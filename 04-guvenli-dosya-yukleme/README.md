# Güvenli Dosya Yükleme Demo'su

Yerel eğitim demosu. Flask ile yalnızca PDF/TXT kabul eder, boyut sınırlar, UUID dosya adı verir ve uygulamayı loopback adresine bağlar. Bu örnek üretim için hazır değildir; zararlı yazılım taraması yapmaz.

## Çalıştırma
`python -m pip install -r requirements.txt`
`python app.py`
Tarayıcıda `http://127.0.0.1:5000` adresini aç. Yüklenen dosyalar `uploads/` altında saklanır.

Üretim tasarımında içerik doğrulama, zararlı yazılım taraması, erişim kontrolü, hız sınırı, CSRF koruması ve web kökü dışında depolama gibi ek önlemler gerekir.
