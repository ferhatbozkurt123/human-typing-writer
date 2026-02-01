#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İnsan Benzeri Yazım Simülatörü - Örnek Kullanım
Example usage for Human-like Typing Simulator
"""

import sys
import os

# Ana modülü import et
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from human_typing_simulator import HumanTypingSimulator, TypingSpeed

def example_basic_usage():
    """Temel kullanım örneği"""
    print("📝 TEMEL KULLANIM ÖRNEĞİ")
    print("="*50)
    
    simulator = HumanTypingSimulator()
    
    # Ayarları manuel olarak belirle
    simulator.typing_speed = TypingSpeed.MEDIUM
    simulator.error_frequency = 35  # Her 35 harfte bir hata
    
    # Test metni
    test_text = """Merhaba! Bu bir test metnidir.

Bu program, yapay zeka tarafından üretilen metinleri doğal bir şekilde yazmak için tasarlanmıştır.

Özellikler:
- Farklı yazma hızları
- Yazım hatası simülasyonu
- Doğal gecikmeler
- Türkçe karakter desteği

Teşekkürler!"""
    
    print(f"Yazılacak metin:\n{test_text}")
    print(f"Yazma hızı: {simulator.typing_speed}")
    print(f"Hata sıklığı: Her {simulator.error_frequency} harfte bir")
    
    # Not: Gerçek yazım için countdown ve type_text çağrılmalı
    print("\n⚠️  Bu sadece bir örnek. Gerçek yazım için ana programı kullanın.")

def example_custom_configuration():
    """Özel konfigürasyon örneği"""
    print("\n🔧 ÖZEL KONFİGÜRASYON ÖRNEĞİ")
    print("="*50)
    
    simulator = HumanTypingSimulator()
    
    # Hızlı yazma, düşük hata
    simulator.typing_speed = TypingSpeed.FAST
    simulator.error_frequency = 50
    
    print("Hızlı yazma modu:")
    print(f"- Hız: {simulator.typing_speed}")
    print(f"- Hata sıklığı: Her {simulator.error_frequency} harfte bir")
    
    # Yavaş yazma, yüksek hata
    simulator.typing_speed = TypingSpeed.SLOW
    simulator.error_frequency = 24
    
    print("\nYavaş yazma modu:")
    print(f"- Hız: {simulator.typing_speed}")
    print(f"- Hata sıklığı: Her {simulator.error_frequency} harfte bir")

def example_text_samples():
    """Farklı metin örnekleri"""
    print("\n📄 METİN ÖRNEKLERİ")
    print("="*50)
    
    samples = {
        "E-posta": """Sayın Yetkili,

Bu e-posta ile size bilgi vermek istiyorum.

Konu hakkında detaylı açıklama yapmak gerekirse, 
sistemimizde bazı iyileştirmeler yapılması gerekiyor.

Saygılarımla,
[İsim]""",
        
        "Rapor": """RAPOR

1. Giriş
Bu rapor, projenin mevcut durumunu değerlendirmektedir.

2. Bulgular
- Sistem performansı tatmin edici
- Kullanıcı memnuniyeti yüksek
- Teknik sorunlar minimal

3. Sonuç
Proje başarıyla tamamlanmıştır.""",
        
        "Türkçe Karakterler": """Türkçe karakterler: ç, ğ, ı, ö, ş, ü

Bu metin Türkçe karakterlerin doğru yazılmasını test eder.
Özellikle ğ, ı, ö, ü gibi karakterlerin yazımı önemlidir.

Örnek kelimeler:
- Çocuk
- Gölge
- Işık
- Öğrenci
- Şeker
- Üzgün"""
    }
    
    for title, text in samples.items():
        print(f"\n{title}:")
        print("-" * 30)
        print(text[:100] + "..." if len(text) > 100 else text)

def example_typing_patterns():
    """Farklı yazım desenleri"""
    print("\n🎯 YAZIM DESENLERİ")
    print("="*50)
    
    patterns = {
        "Hızlı ve Hatasız": {
            "speed": TypingSpeed.FAST,
            "error_freq": 0,
            "description": "Hızlı yazma, hata yok"
        },
        "Orta Hız, Az Hata": {
            "speed": TypingSpeed.MEDIUM,
            "error_freq": 50,
            "description": "Normal yazma hızı, nadir hatalar"
        },
        "Yavaş ve Dikkatli": {
            "speed": TypingSpeed.SLOW,
            "error_freq": 35,
            "description": "Yavaş ve dikkatli yazma"
        },
        "Karma ve Gerçekçi": {
            "speed": TypingSpeed.MIXED,
            "error_freq": 24,
            "description": "Değişken hız, sık hatalar"
        }
    }
    
    for name, config in patterns.items():
        print(f"\n{name}:")
        print(f"  - {config['description']}")
        print(f"  - Hız: {config['speed']}")
        print(f"  - Hata: Her {config['error_freq']} harfte bir" if config['error_freq'] > 0 else "  - Hata: Yok")

def show_usage_tips():
    """Kullanım ipuçları"""
    print("\n💡 KULLANIM İPUÇLARI")
    print("="*50)
    
    tips = [
        "🎯 Hedef alanı seçmeden önce o alana tıklayın",
        "⏰ 5 saniye geri sayım sırasında hazır olun",
        "⌨️ Yazım sırasında fareyi hareket ettirmeyin",
        "⏹️ ESC tuşu ile yazımı durdurabilirsiniz",
        "📝 Uzun metinler için Ctrl+D kullanın",
        "🔧 Farklı hızları deneyerek en uygun olanı bulun",
        "🐛 Hata simülasyonu gerçekçilik katacaktır",
        "🛡️ PyAutoGUI güvenlik ayarları aktif"
    ]
    
    for tip in tips:
        print(f"  {tip}")

def main():
    """Ana fonksiyon"""
    print("🎯 İNSAN BENZERİ YAZIM SİMÜLATÖRÜ - ÖRNEKLER")
    print("="*60)
    
    try:
        example_basic_usage()
        example_custom_configuration()
        example_text_samples()
        example_typing_patterns()
        show_usage_tips()
        
        print("\n" + "="*60)
        print("🚀 Programı çalıştırmak için:")
        print("   python human_typing_simulator.py")
        print("="*60)
        
    except KeyboardInterrupt:
        print("\n👋 Örnekler sonlandırıldı.")
    except Exception as e:
        print(f"\n❌ Hata oluştu: {e}")

if __name__ == "__main__":
    main() 