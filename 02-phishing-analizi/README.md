# Phishing E-posta Analiz Aracı

Çevrimdışı çalışır; URL'leri ziyaret etmez, DNS sorgusu yapmaz ve e-posta göndermez.

## Kullanım
`python analyzer.py sample.eml` veya `python analyzer.py --text "From: ...` biçiminde kullan.

## Portfolyo geliştirmesi
SPF/DKIM/DMARC sonuçlarını e-posta başlıklarından yorumla (başlık yoksa sonuç uydurma), JSON çıktı ve güvenli örnek EML ekle. Tespitler kesin hüküm değil, inceleme işaretidir.
