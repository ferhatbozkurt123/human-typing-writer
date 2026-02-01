# İnsan Benzeri Yazım Simülatörü

Bu proje, yapay zeka tarafından üretilen metinleri doğal bir şekilde yazmak için tasarlanmış bir yazım simülatörüdür. Yazım davranışı mümkün olduğunca insan benzeri olacak şekilde tasarlanmıştır.

## 🎯 Özellikler

### Masaüstü Uygulaması (GUI)
- **Modern arayüz**: Tkinter tabanlı kullanıcı dostu arayüz
- **Metin girişi**: Doğrudan yazma veya dosyadan yükleme
- **Ayarlar paneli**: Yazma hızı ve hata sıklığı seçimi
- **Gerçek zamanlı ilerleme**: İlerleme çubuğu ve durum mesajları
- **Kontrol butonları**: Başlat, durdur, temizle
- **Güvenli çıkış**: İşlem devam ederken uyarı

### Yazım Simülasyonu
- **Farklı yazma hızları**: Yavaş, Orta, Hızlı, Karma
- **Yazım hatası simülasyonu**: Gerçekçi hata yapma ve düzeltme
- **Doğal gecikmeler**: Rastgele hız değişimleri
- **Türkçe karakter desteği**: Ç, Ğ, I, Ö, Ş, Ü karakterleri
- **Özel karakter desteği**: Enter, Tab, Space

### Güvenlik
- **ESC tuşu ile durdurma**: Acil durum durdurma
- **PyAutoGUI güvenlik**: FAILSAFE özelliği aktif
- **Thread güvenliği**: Arayüz donmaz

## 🚀 Kurulum

### Gereksinimler
```bash
pip install -r requirements.txt
```

### Bağımlılıklar
- `pyautogui==0.9.54` - Fare ve klavye kontrolü
- `pynput==1.7.6` - Klavye dinleme
- `tkinter` - Masaüstü arayüzü (Python ile birlikte gelir)
- `pillow==10.0.0` - Görsel işleme

## 📖 Kullanım

### Masaüstü Uygulaması (Önerilen)
```bash
python human_typing_simulator_gui.py
```

### Komut Satırı Uygulaması
```bash
python human_typing_simulator.py
```

## 🎮 Nasıl Kullanılır

### Masaüstü Uygulaması

1. **Metin Girin**: Üst kısımdaki metin alanına yazılacak metni yapıştırın
2. **Dosya Yükleyin**: "📁 Dosyadan Yükle" butonu ile .txt dosyası yükleyin
3. **Ayarları Yapın**:
   - **Yazma Hızı**: Yavaş, Orta, Hızlı, Karma
   - **Hata Sıklığı**: Yok, Düşük, Orta, Yüksek
4. **Başlatın**: "🚀 Yazımı Başlat" butonuna tıklayın
5. **Hedef Alanı Seçin**: 5 saniye içinde yazılacak alana tıklayın
6. **İzleyin**: İlerleme çubuğu ve durum mesajlarını takip edin
7. **Durdurun**: "⏹️ Durdur" butonu veya ESC tuşu ile durdurun

### Komut Satırı Uygulaması

1. Programı çalıştırın
2. Yazma hızını seçin (1-4)
3. Hata sıklığını seçin (0-3)
4. Metni girin (Ctrl+D ile bitirin)
5. 5 saniye içinde hedef alana tıklayın
6. ESC tuşu ile durdurun

## ⚙️ Ayarlar

### Yazma Hızları
- **Yavaş**: 0.15-0.25 saniye arası gecikme
- **Orta**: 0.08-0.15 saniye arası gecikme
- **Hızlı**: 0.03-0.08 saniye arası gecikme
- **Karma**: 0.03-0.25 saniye arası gecikme

### Hata Sıklıkları
- **Yok**: Hata simülasyonu yapılmaz
- **Düşük**: Her 50 harfte bir hata
- **Orta**: Her 35 harfte bir hata
- **Yüksek**: Her 24 harfte bir hata

## 🔧 Teknik Detaylar

### Yazım Hatası Simülasyonu
- Benzer harfler arasından rastgele seçim
- Türkçe karakterler için özel harf eşleştirmeleri
- Gerçekçi düzeltme süreleri

### Güvenlik Özellikleri
- PyAutoGUI FAILSAFE aktif (fare sol üst köşeye götürülerek durdurma)
- ESC tuşu ile acil durdurma
- Thread güvenliği

### Performans
- Ayrı thread'de yazım işlemi
- UI donmaz
- Gerçek zamanlı güncelleme

## 📁 Dosya Yapısı

```
human_typing_simulator/
├── human_typing_simulator_gui.py    # Masaüstü uygulaması
├── human_typing_simulator.py        # Komut satırı uygulaması
├── requirements.txt                 # Bağımlılıklar
├── README.md                       # Bu dosya
├── example_usage.py                # Örnek kullanım
└── test_simulator.py               # Test dosyası
```

## ⚠️ Uyarılar

- Bu program sadece eğitim ve test amaçlıdır
- Kötü niyetli kullanımlardan sorumlu değiliz
- Kullanmadan önce hedef uygulamanın kullanım şartlarını kontrol edin
- Otomatik yazım bazı platformlarda yasak olabilir

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Commit yapın (`git commit -m 'Add some AmazingFeature'`)
4. Push yapın (`git push origin feature/AmazingFeature`)
5. Pull Request açın

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.

## 🆘 Destek

Sorun yaşarsanız:
1. GitHub Issues bölümünde sorun bildirin
2. Detaylı hata mesajı ve sistem bilgisi ekleyin
3. Adım adım yeniden üretim talimatları verin

---

**Not**: Bu araç sadece eğitim amaçlıdır. Kullanım sorumluluğu size aittir. 