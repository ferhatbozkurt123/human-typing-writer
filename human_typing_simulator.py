#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İnsan Benzeri Yazım Simülatörü
Human-like Typing Simulator

Bu program, yapay zeka tarafından üretilen metinleri doğal bir şekilde yazmak için
kullanılır. Yazım davranışı mümkün olduğunca insan benzeri olacak şekilde tasarlanmıştır.

Özellikler:
- Farklı yazma hızları (Yavaş, Orta, Hızlı, Karma)
- Yazım hatası simülasyonu
- Doğal gecikmeler ve rastgele hız değişimleri
- Hedef alan seçimi
- İptal etme özelliği
"""

import time
import random
import string
import sys
import threading
from typing import Dict, List, Tuple, Optional
import pyautogui
from pynput import keyboard

# PyAutoGUI güvenlik ayarları
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.01

class TypingSpeed:
    """Yazma hızı sabitleri"""
    SLOW = (0.15, 0.25)
    MEDIUM = (0.08, 0.15)
    FAST = (0.03, 0.08)
    MIXED = (0.03, 0.25)

class HumanTypingSimulator:
    """İnsan benzeri yazım simülatörü ana sınıfı"""
    
    def __init__(self):
        self.is_running = False
        self.should_stop = False
        self.typing_speed = TypingSpeed.MEDIUM
        self.error_frequency = 0  # Her X harfte bir hata
        self.text_to_type = ""
        self.current_position = 0
        
        # Klavye dinleyicisi
        self.keyboard_listener = None
        
    def setup_keyboard_listener(self):
        """ESC tuşu ile durdurma için klavye dinleyicisi kurulumu"""
        def on_press(key):
            try:
                if key == keyboard.Key.esc:
                    print("\n⚠️  Yazım işlemi iptal ediliyor...")
                    self.should_stop = True
                    return False
            except AttributeError:
                pass
        
        self.keyboard_listener = keyboard.Listener(on_press=on_press)
        self.keyboard_listener.start()
    
    def get_typing_speed(self) -> Tuple[float, float]:
        """Kullanıcıdan yazma hızını alır"""
        print("\n" + "="*50)
        print("🎯 YAZMA HIZI SEÇİN")
        print("="*50)
        print("1. Yavaş (0.15-0.25 saniye)")
        print("2. Orta (0.08-0.15 saniye)")
        print("3. Hızlı (0.03-0.08 saniye)")
        print("4. Karma (0.03-0.25 saniye)")
        print("="*50)
        
        while True:
            try:
                choice = input("Seçiminiz (1-4): ").strip()
                if choice == "1":
                    return TypingSpeed.SLOW
                elif choice == "2":
                    return TypingSpeed.MEDIUM
                elif choice == "3":
                    return TypingSpeed.FAST
                elif choice == "4":
                    return TypingSpeed.MIXED
                else:
                    print("❌ Geçersiz seçim! Lütfen 1-4 arasında bir sayı girin.")
            except KeyboardInterrupt:
                print("\n👋 Program sonlandırılıyor...")
                sys.exit(0)
    
    def get_error_frequency(self) -> int:
        """Kullanıcıdan hata sıklığını alır"""
        print("\n" + "="*50)
        print("🐛 YAZIM HATASI SİMÜLASYONU")
        print("="*50)
        print("0. Hata simülasyonu yok")
        print("1. Düşük (her 50 harfte bir)")
        print("2. Orta (her 35 harfte bir)")
        print("3. Yüksek (her 24 harfte bir)")
        print("="*50)
        
        while True:
            try:
                choice = input("Seçiminiz (0-3): ").strip()
                if choice == "0":
                    return 0
                elif choice == "1":
                    return 50
                elif choice == "2":
                    return 35
                elif choice == "3":
                    return 24
                else:
                    print("❌ Geçersiz seçim! Lütfen 0-3 arasında bir sayı girin.")
            except KeyboardInterrupt:
                print("\n👋 Program sonlandırılıyor...")
                sys.exit(0)
    
    def get_text_input(self) -> str:
        """Kullanıcıdan yazılacak metni alır"""
        print("\n" + "="*50)
        print("📝 YAZILACAK METNİ GİRİN")
        print("="*50)
        print("Metni aşağıya yapıştırın ve Enter'a basın:")
        print("(Çok satırlı metinler için Ctrl+D kullanabilirsiniz)")
        print("="*50)
        
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        except KeyboardInterrupt:
            print("\n👋 Program sonlandırılıyor...")
            sys.exit(0)
        
        return '\n'.join(lines)
    
    def countdown(self, seconds: int, message: str):
        """Geri sayım yapar"""
        print(f"\n⏰ {message}")
        for i in range(seconds, 0, -1):
            if self.should_stop:
                return False
            print(f"   {i}...", end=' ', flush=True)
            time.sleep(1)
        print("BAŞLA!")
        return True
    
    def get_random_delay(self) -> float:
        """Seçilen hız aralığında rastgele gecikme döndürür"""
        min_delay, max_delay = self.typing_speed
        return random.uniform(min_delay, max_delay)
    
    def is_alphabetic(self, char: str) -> bool:
        """Karakterin alfabetik olup olmadığını kontrol eder"""
        return char.isalpha()
    
    def get_random_typo(self, correct_char: str) -> str:
        """Yanlış harf üretir"""
        if not self.is_alphabetic(correct_char):
            return correct_char
        
        # Türkçe karakterler için özel harfler
        turkish_chars = "çğıöşü"
        similar_chars = {
            'a': ['s', 'q', 'z'],
            'b': ['v', 'g', 'n'],
            'c': ['v', 'x', 'z'],
            'ç': ['c', 'v', 'x'],
            'd': ['s', 'e', 'f'],
            'e': ['w', 'r', 'd'],
            'f': ['d', 'r', 'g'],
            'g': ['f', 't', 'h'],
            'ğ': ['g', 'h', 'j'],
            'h': ['g', 'y', 'j'],
            'ı': ['u', 'o', 'k'],
            'i': ['u', 'o', 'k'],
            'j': ['h', 'u', 'k'],
            'k': ['j', 'i', 'l'],
            'l': ['k', 'o', 'p'],
            'm': ['n', 'j', 'k'],
            'n': ['b', 'h', 'm'],
            'o': ['i', 'p', 'l'],
            'ö': ['o', 'p', 'l'],
            'p': ['o', 'l', ';'],
            'q': ['w', 'a', 's'],
            'r': ['e', 'd', 'f'],
            's': ['a', 'w', 'd'],
            'ş': ['s', 'a', 'd'],
            't': ['r', 'f', 'g'],
            'u': ['y', 'h', 'j'],
            'ü': ['u', 'y', 'h'],
            'v': ['c', 'b', 'g'],
            'w': ['q', 's', 'e'],
            'x': ['z', 'c', 'v'],
            'y': ['t', 'u', 'h'],
            'z': ['a', 's', 'x']
        }
        
        char_lower = correct_char.lower()
        if char_lower in similar_chars:
            return random.choice(similar_chars[char_lower])
        else:
            # Rastgele harf seç
            all_chars = string.ascii_lowercase + turkish_chars
            return random.choice(all_chars)
    
    def type_character(self, char: str):
        """Tek bir karakteri yazar"""
        if self.should_stop:
            return False
        
        # Özel karakterler için özel işlemler
        if char == '\n':
            pyautogui.press('enter')
        elif char == '\t':
            pyautogui.press('tab')
        elif char == ' ':
            pyautogui.press('space')
        else:
            pyautogui.write(char)
        
        return True
    
    def simulate_typo(self, correct_char: str) -> bool:
        """Yazım hatası simüle eder"""
        if not self.is_alphabetic(correct_char):
            return self.type_character(correct_char)
        
        # Yanlış harf yaz
        wrong_char = self.get_random_typo(correct_char)
        if not self.type_character(wrong_char):
            return False
        
        # Kısa gecikme
        time.sleep(random.uniform(0.1, 0.3))
        
        # Backspace ile sil
        pyautogui.press('backspace')
        
        # Kısa gecikme
        time.sleep(random.uniform(0.05, 0.15))
        
        # Doğru harfi yaz
        return self.type_character(correct_char)
    
    def type_text(self, text: str):
        """Metni insan benzeri şekilde yazar"""
        self.is_running = True
        self.should_stop = False
        self.text_to_type = text
        self.current_position = 0
        
        print(f"\n🚀 Yazım başlıyor...")
        print(f"📊 Toplam karakter sayısı: {len(text)}")
        print(f"⚡ Yazma hızı: {self.typing_speed}")
        print(f"🐛 Hata sıklığı: Her {self.error_frequency} harfte bir" if self.error_frequency > 0 else "🐛 Hata simülasyonu: Kapalı")
        print(f"⏹️  Durdurmak için ESC tuşuna basın")
        
        alphabetic_count = 0
        
        for i, char in enumerate(text):
            if self.should_stop:
                print("\n⏹️  Yazım işlemi durduruldu.")
                break
            
            self.current_position = i
            
            # Alfabetik karakter sayacı
            if self.is_alphabetic(char):
                alphabetic_count += 1
            
            # Yazım hatası simülasyonu
            should_make_typo = (
                self.error_frequency > 0 and 
                self.is_alphabetic(char) and 
                alphabetic_count % self.error_frequency == 0
            )
            
            if should_make_typo:
                print(f"🐛 Hata simülasyonu: '{char}' karakteri için")
                success = self.simulate_typo(char)
            else:
                success = self.type_character(char)
            
            if not success:
                break
            
            # İlerleme göstergesi
            if i % 50 == 0 and i > 0:
                progress = (i / len(text)) * 100
                print(f"📈 İlerleme: %{progress:.1f} ({i}/{len(text)})")
            
            # Doğal gecikme
            delay = self.get_random_delay()
            time.sleep(delay)
        
        self.is_running = False
        if not self.should_stop:
            print(f"\n✅ Yazım tamamlandı! {len(text)} karakter yazıldı.")
    
    def run(self):
        """Ana program döngüsü"""
        print("🎯 İNSAN BENZERİ YAZIM SİMÜLATÖRÜ")
        print("="*50)
        print("Bu program, metni doğal bir şekilde yazar.")
        print("Yapay zeka tespitini engellemek için tasarlanmıştır.")
        print("="*50)
        
        try:
            # Klavye dinleyicisini başlat
            self.setup_keyboard_listener()
            
            # Kullanıcı tercihlerini al
            self.typing_speed = self.get_typing_speed()
            self.error_frequency = self.get_error_frequency()
            text = self.get_text_input()
            
            if not text.strip():
                print("❌ Boş metin girildi. Program sonlandırılıyor.")
                return
            
            # Hedef alan seçimi için geri sayım
            if not self.countdown(5, "5 saniye içinde yazılacak alana tıklayın:"):
                return
            
            # Metni yaz
            self.type_text(text)
            
        except KeyboardInterrupt:
            print("\n👋 Program kullanıcı tarafından sonlandırıldı.")
        except Exception as e:
            print(f"\n❌ Hata oluştu: {e}")
        finally:
            # Klavye dinleyicisini durdur
            if self.keyboard_listener:
                self.keyboard_listener.stop()

def main():
    """Ana fonksiyon"""
    simulator = HumanTypingSimulator()
    simulator.run()

if __name__ == "__main__":
    main() 