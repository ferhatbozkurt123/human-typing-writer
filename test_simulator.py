#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İnsan Benzeri Yazım Simülatörü Test Dosyası
Test file for Human-like Typing Simulator
"""

import unittest
from unittest.mock import patch, MagicMock
import time
import sys
import os

# Ana modülü import et
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from human_typing_simulator import HumanTypingSimulator, TypingSpeed

class TestHumanTypingSimulator(unittest.TestCase):
    """HumanTypingSimulator sınıfı için test sınıfı"""
    
    def setUp(self):
        """Her test öncesi çalışır"""
        self.simulator = HumanTypingSimulator()
    
    def test_typing_speed_constants(self):
        """Yazma hızı sabitlerini test eder"""
        self.assertEqual(TypingSpeed.SLOW, (0.15, 0.25))
        self.assertEqual(TypingSpeed.MEDIUM, (0.08, 0.15))
        self.assertEqual(TypingSpeed.FAST, (0.03, 0.08))
        self.assertEqual(TypingSpeed.MIXED, (0.03, 0.25))
    
    def test_is_alphabetic(self):
        """Alfabetik karakter kontrolünü test eder"""
        self.assertTrue(self.simulator.is_alphabetic('a'))
        self.assertTrue(self.simulator.is_alphabetic('Z'))
        self.assertTrue(self.simulator.is_alphabetic('ç'))
        self.assertTrue(self.simulator.is_alphabetic('ğ'))
        self.assertFalse(self.simulator.is_alphabetic('1'))
        self.assertFalse(self.simulator.is_alphabetic('!'))
        self.assertFalse(self.simulator.is_alphabetic(' '))
        self.assertFalse(self.simulator.is_alphabetic('\n'))
    
    def test_get_random_delay(self):
        """Rastgele gecikme üretimini test eder"""
        self.simulator.typing_speed = TypingSpeed.MEDIUM
        for _ in range(100):
            delay = self.simulator.get_random_delay()
            self.assertGreaterEqual(delay, 0.08)
            self.assertLessEqual(delay, 0.15)
    
    def test_get_random_typo(self):
        """Yanlış harf üretimini test eder"""
        # Alfabetik olmayan karakterler için
        self.assertEqual(self.simulator.get_random_typo('1'), '1')
        self.assertEqual(self.simulator.get_random_typo('!'), '!')
        
        # Alfabetik karakterler için
        typo = self.simulator.get_random_typo('a')
        self.assertIsInstance(typo, str)
        self.assertNotEqual(typo, 'a')
        
        typo = self.simulator.get_random_typo('ç')
        self.assertIsInstance(typo, str)
        self.assertNotEqual(typo, 'ç')
    
    def test_countdown(self):
        """Geri sayım fonksiyonunu test eder"""
        # Normal geri sayım
        start_time = time.time()
        result = self.simulator.countdown(2, "Test countdown")
        end_time = time.time()
        
        self.assertTrue(result)
        self.assertGreaterEqual(end_time - start_time, 2)
        
        # Durdurma ile geri sayım
        self.simulator.should_stop = True
        result = self.simulator.countdown(5, "Test countdown with stop")
        self.assertFalse(result)
    
    @patch('builtins.input')
    def test_get_typing_speed(self, mock_input):
        """Yazma hızı seçimini test eder"""
        # Geçerli seçimler
        test_cases = [
            ('1', TypingSpeed.SLOW),
            ('2', TypingSpeed.MEDIUM),
            ('3', TypingSpeed.FAST),
            ('4', TypingSpeed.MIXED)
        ]
        
        for input_value, expected in test_cases:
            mock_input.return_value = input_value
            result = self.simulator.get_typing_speed()
            self.assertEqual(result, expected)
    
    @patch('builtins.input')
    def test_get_error_frequency(self, mock_input):
        """Hata sıklığı seçimini test eder"""
        # Geçerli seçimler
        test_cases = [
            ('0', 0),
            ('1', 50),
            ('2', 35),
            ('3', 24)
        ]
        
        for input_value, expected in test_cases:
            mock_input.return_value = input_value
            result = self.simulator.get_error_frequency()
            self.assertEqual(result, expected)
    
    @patch('builtins.input')
    def test_get_text_input(self, mock_input):
        """Metin girişini test eder"""
        mock_input.side_effect = ['Test metni', 'İkinci satır', EOFError]
        
        result = self.simulator.get_text_input()
        expected = 'Test metni\nİkinci satır'
        self.assertEqual(result, expected)
    
    @patch('pyautogui.write')
    @patch('pyautogui.press')
    def test_type_character(self, mock_press, mock_write):
        """Karakter yazma fonksiyonunu test eder"""
        # Normal karakter
        self.simulator.type_character('a')
        mock_write.assert_called_with('a')
        
        # Özel karakterler
        self.simulator.type_character('\n')
        mock_press.assert_called_with('enter')
        
        self.simulator.type_character('\t')
        mock_press.assert_called_with('tab')
        
        self.simulator.type_character(' ')
        mock_press.assert_called_with('space')
    
    @patch('pyautogui.write')
    @patch('pyautogui.press')
    @patch('time.sleep')
    def test_simulate_typo(self, mock_sleep, mock_press, mock_write):
        """Yazım hatası simülasyonunu test eder"""
        # Mock'ları sıfırla
        mock_write.reset_mock()
        mock_press.reset_mock()
        
        # Alfabetik olmayan karakter
        result = self.simulator.simulate_typo('!')
        mock_write.assert_called_with('!')
        self.assertTrue(result)
        
        # Mock'ları sıfırla
        mock_write.reset_mock()
        mock_press.reset_mock()
        
        # Alfabetik karakter
        with patch.object(self.simulator, 'get_random_typo', return_value='b'):
            result = self.simulator.simulate_typo('a')
            
            # Yanlış harf yazılmalı
            self.assertIn('b', [call.args[0] for call in mock_write.call_args_list])
            # Backspace basılmalı
            self.assertIn('backspace', [call.args[0] for call in mock_press.call_args_list])
            # Doğru harf yazılmalı
            self.assertIn('a', [call.args[0] for call in mock_write.call_args_list])
            self.assertTrue(result)

class TestIntegration(unittest.TestCase):
    """Entegrasyon testleri"""
    
    def setUp(self):
        """Her test öncesi çalışır"""
        self.simulator = HumanTypingSimulator()
    
    @patch('pyautogui.write')
    @patch('pyautogui.press')
    @patch('time.sleep')
    def test_type_text_integration(self, mock_sleep, mock_press, mock_write):
        """Metin yazma entegrasyon testi"""
        test_text = "Merhaba dünya!"
        self.simulator.typing_speed = TypingSpeed.FAST
        self.simulator.error_frequency = 0  # Hata simülasyonu kapalı
        
        self.simulator.type_text(test_text)
        
        # Her karakter için write çağrılmalı (boşluk karakteri için press kullanılır)
        total_calls = mock_write.call_count + mock_press.call_count
        self.assertGreaterEqual(total_calls, len(test_text))
        
        # Gecikme çağrıları yapılmalı
        self.assertGreater(mock_sleep.call_count, 0)

def run_tests():
    """Testleri çalıştırır"""
    print("🧪 İnsan Benzeri Yazım Simülatörü Testleri Başlıyor...")
    print("="*60)
    
    # Test suite oluştur
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestHumanTypingSimulator)
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Testleri çalıştır
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("="*60)
    if result.wasSuccessful():
        print("✅ Tüm testler başarıyla geçti!")
    else:
        print("❌ Bazı testler başarısız oldu.")
        print(f"Başarısız test sayısı: {len(result.failures)}")
        print(f"Hata sayısı: {len(result.errors)}")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1) 