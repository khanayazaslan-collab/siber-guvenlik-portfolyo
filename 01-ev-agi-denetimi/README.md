# Ev Ağı Güvenlik Denetimi

**Süre:** 4–6 saat · **Seviye:** Başlangıç

## Amaç
Kendi ev ağındaki cihaz envanterini çıkarıp yapılandırma risklerini belgelemek. Bu proje otomatik port taraması yapmaz; yönlendirici yönetim ekranı ve cihazların yerel ayarları üzerinden manuel kontrol içindir.

## Kapsam formu
- Ağ sahibi ve denetim tarihi:
- İzin verilen cihazlar/ağ:
- Hariç tutulan cihazlar:
- Denetim yöntemi (yönlendirici arayüzü, cihaz ayarları):
- Yedekleme ve geri alma planı:

## Kontrol listesi
- [ ] Yönlendirici yönetici parolası varsayılan değil ve benzersiz.
- [ ] WPA2-AES veya WPA3 etkin; WEP/TKIP kapalı.
- [ ] WPS gerekmiyorsa kapalı.
- [ ] Yönlendirici ve cihaz yazılımları güncel.
- [ ] Misafir ağı ana ağdan ayrılmış.
- [ ] Uzaktan yönetim gerekmiyorsa kapalı.
- [ ] Kullanılmayan port yönlendirmeleri kaldırılmış.
- [ ] Bağlı cihazlar tanınıyor; bilinmeyen cihazlar doğrulanmış.

## Bulgu şablonu
| ID | Varlık | Bulgu | Etki | Öncelik | Önerilen düzeltme | Durum |
|---|---|---|---|---|---|---|
| H-01 | Yönlendirici | Örnek: WPS açık | Yetkisiz erişim riski | Orta | WPS'yi kapat, yeniden doğrula | Açık |

## Teslim
Bir ağ diyagramı (kişisel IP/MAC bilgilerini sansürle), anonimleştirilmiş bulgu tablosu ve düzeltme sonrası doğrulama notu ekle.
