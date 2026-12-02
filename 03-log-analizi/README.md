# Log Analiz ve Uyarı Sistemi

CSV biçimi: `timestamp,source,user,event`. Araç başarısız girişleri kullanıcı ve kaynak adresine göre sayar; eşik üzerindeki grupları listeler. Yalnızca verilen dosyayı okur.

## Kullanım
`python analyze.py sample.csv --threshold 3`

Gerçek günlükleri paylaşmadan önce kullanıcı adlarını ve IP adreslerini maskele. Eşik uyarısı saldırı kanıtı değildir; meşru hatalı girişlerden de kaynaklanabilir.
