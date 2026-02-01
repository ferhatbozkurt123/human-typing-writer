#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İnsan Benzeri Yazım Simülatörü - Masaüstü Uygulaması
Human-like Typing Simulator - Desktop Application

Bu program, yapay zeka tarafından üretilen metinleri doğal bir şekilde yazmak için
kullanılır. Yazım davranışı mümkün olduğunca insan benzeri olacak şekilde tasarlanmıştır.

Özellikler:
- Modern masaüstü arayüzü
- Farklı yazma hızları (Yavaş, Orta, Hızlı, Karma)
- Yazım hatası simülasyonu
- Doğal gecikmeler ve rastgele hız değişimleri
- Gerçek zamanlı ilerleme takibi
- İptal etme özelliği
"""

# Gerekli importlar
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
import random
import string
import pyautogui
import keyboard
from typing import Dict, List, Tuple, Optional
import os
import numpy as np
import platform
try:
    import pygetwindow as gw
except ImportError:
    gw = None
import subprocess

# PyAutoGUI güvenlik ayarları
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.01

class HumanTypingSimulatorGUI:
    """İnsan benzeri yazım simülatörü GUI sınıfı"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Simulator")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        self.root.configure(bg='#f8f9fa')
        
        # Modern tema renkleri
        self.colors = {
            'bg': '#f8f9fa',
            'card_bg': '#ffffff',
            'primary': '#007bff',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'secondary': '#6c757d',
            'light': '#e9ecef',
            'dark': '#343a40',
            'text': '#212529',
            'text_secondary': '#6c757d',
            'border': '#dee2e6'
        }
        
        # Simülatör değişkenleri
        self.is_running = False
        self.should_stop = False
        self.typing_speed = (0.15, 0.25)
        self.error_frequency = 0
        self.text_to_type = ""
        self.current_position = 0
        
        # GUI bileşenleri
        self.setup_ui()
        
    def setup_ui(self):
        """Kullanıcı arayüzünü kurar"""
        # Ana container
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Başlık
        title_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, text="⌨️ Typing Simulator", 
                              font=("SF Pro Display", 24, "bold"),
                              bg=self.colors['bg'], fg=self.colors['primary'])
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Human-like typing simulation", 
                                 font=("SF Pro Display", 12),
                                 bg=self.colors['bg'], fg=self.colors['text_secondary'])
        subtitle_label.pack()
        
        # Ana içerik alanı
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Sol panel
        left_panel = tk.Frame(content_frame, bg=self.colors['bg'])
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Sağ panel
        right_panel = tk.Frame(content_frame, bg=self.colors['bg'])
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Sol panel içeriği
        self.setup_left_panel(left_panel)
        
        # Sağ panel içeriği
        self.setup_right_panel(right_panel)
        
        # Başlangıç mesajı
        self.log_message("🚀 Typing Simulator başlatıldı")
        self.log_message("📝 Metin girin veya dosya yükleyin")
        
    def setup_left_panel(self, parent):
        """Sol panel bileşenlerini kurar"""
        # Metin girişi kartı
        text_card = self.create_card(parent, "📝 Yazılacak Metin")
        text_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Metin alanı
        text_frame = tk.Frame(text_card, bg=self.colors['card_bg'])
        text_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
        
        self.text_area = scrolledtext.ScrolledText(
            text_frame, 
            height=12, 
            width=35,
            wrap=tk.WORD,
            font=("SF Mono", 11),
            bg=self.colors['card_bg'],
            fg=self.colors['text'],
            insertbackground=self.colors['primary'],
            selectbackground=self.colors['light'],
            relief=tk.FLAT,
            bd=1,
            highlightthickness=1,
            highlightcolor=self.colors['border'],
            highlightbackground=self.colors['border']
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        # Dosya yükleme butonu
        load_button = tk.Button(text_card, text="📁 Dosya Yükle", 
                               command=self.load_file,
                               bg=self.colors['primary'],
                               fg='white',
                               font=("SF Pro Display", 11),
                               relief=tk.FLAT,
                               bd=0,
                               padx=20,
                               pady=8,
                               cursor="hand2")
        load_button.pack(pady=(0, 12))
        
        # Ayarlar kartı
        settings_card = self.create_card(parent, "⚙️ Ayarlar")
        settings_card.pack(fill=tk.X, pady=(0, 10))
        
        # Hız ayarı
        speed_frame = tk.Frame(settings_card, bg=self.colors['card_bg'])
        speed_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
        
        speed_label = tk.Label(speed_frame, text="⚡ Yazma Hızı", 
                              font=("SF Pro Display", 12, "bold"),
                              bg=self.colors['card_bg'], fg=self.colors['text'])
        speed_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.speed_var = tk.IntVar(value=50)
        self.speed_slider = tk.Scale(speed_frame, from_=0, to=100, orient=tk.HORIZONTAL, 
                                   variable=self.speed_var, 
                                   bg=self.colors['card_bg'],
                                   fg=self.colors['text'],
                                   highlightbackground=self.colors['card_bg'],
                                   troughcolor=self.colors['light'],
                                   activebackground=self.colors['primary'],
                                   length=200)
        self.speed_slider.pack(fill=tk.X, pady=(0, 5))
        
        self.speed_label = tk.Label(speed_frame, text="Orta hız", 
                                   font=("SF Pro Display", 10),
                                   bg=self.colors['card_bg'], fg=self.colors['text_secondary'])
        self.speed_label.pack(anchor=tk.W)
        
        # Hata sıklığı
        error_frame = tk.Frame(settings_card, bg=self.colors['card_bg'])
        error_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
        
        error_label = tk.Label(error_frame, text="❌ Hata Sıklığı", 
                              font=("SF Pro Display", 12, "bold"),
                              bg=self.colors['card_bg'], fg=self.colors['text'])
        error_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.error_var = tk.StringVar(value="Yok")
        error_combo = ttk.Combobox(error_frame, textvariable=self.error_var,
                                  values=["Yok", "Düşük", "Orta", "Yüksek"], 
                                  state="readonly",
                                  font=("SF Pro Display", 11))
        error_combo.pack(fill=tk.X)
        
        # Hedef pencere
        target_frame = tk.Frame(settings_card, bg=self.colors['card_bg'])
        target_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
        
        target_label = tk.Label(target_frame, text="🎯 Hedef Pencere", 
                               font=("SF Pro Display", 12, "bold"),
                               bg=self.colors['card_bg'], fg=self.colors['text'])
        target_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.target_title_var = tk.StringVar()
        self.target_title_entry = tk.Entry(target_frame, textvariable=self.target_title_var,
                                          font=("SF Pro Display", 11),
                                          bg=self.colors['card_bg'],
                                          fg=self.colors['text'],
                                          insertbackground=self.colors['primary'],
                                          relief=tk.FLAT,
                                          bd=1,
                                          highlightthickness=1,
                                          highlightcolor=self.colors['border'],
                                          highlightbackground=self.colors['border'])
        self.target_title_entry.pack(fill=tk.X)
        
        # Slider event binding
        self.speed_slider.bind("<Motion>", self.update_speed_label)
        self.speed_slider.bind("<ButtonRelease-1>", self.update_speed_label)
        
    def setup_right_panel(self, parent):
        """Sağ panel bileşenlerini kurar"""
        # Kontrol kartı
        control_card = self.create_card(parent, "🎮 Kontroller")
        control_card.pack(fill=tk.X, pady=(0, 10))
        
        # Butonlar
        button_frame = tk.Frame(control_card, bg=self.colors['card_bg'])
        button_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
        
        self.start_button = tk.Button(button_frame, text="🚀 Başlat", 
                                     command=self.start_typing,
                                     bg=self.colors['success'],
                                     fg='white',
                                     font=("SF Pro Display", 12, "bold"),
                                     relief=tk.FLAT,
                                     bd=0,
                                     padx=25,
                                     pady=10,
                                     cursor="hand2")
        self.start_button.pack(fill=tk.X, pady=(0, 8))
        
        self.stop_button = tk.Button(button_frame, text="⏹️ Durdur", 
                                    command=self.stop_typing,
                                    bg=self.colors['danger'],
                                    fg='white',
                                    font=("SF Pro Display", 12),
                                    relief=tk.FLAT,
                                    bd=0,
                                    padx=25,
                                    pady=10,
                                    cursor="hand2",
                                    state="disabled")
        self.stop_button.pack(fill=tk.X, pady=(0, 8))
        
        self.resume_button = tk.Button(button_frame, text="▶️ Devam Et", 
                                      command=self.resume_typing,
                                      bg=self.colors['warning'],
                                      fg='white',
                                      font=("SF Pro Display", 12),
                                      relief=tk.FLAT,
                                      bd=0,
                                      padx=25,
                                      pady=10,
                                      cursor="hand2",
                                      state="disabled")
        self.resume_button.pack(fill=tk.X, pady=(0, 8))
        
        self.clear_button = tk.Button(button_frame, text="🗑️ Temizle", 
                                     command=self.clear_text,
                                     bg=self.colors['secondary'],
                                     fg='white',
                                     font=("SF Pro Display", 12),
                                     relief=tk.FLAT,
                                     bd=0,
                                     padx=25,
                                     pady=10,
                                     cursor="hand2")
        self.clear_button.pack(fill=tk.X)
        
        # İlerleme kartı
        progress_card = self.create_card(parent, "📊 İlerleme")
        progress_card.pack(fill=tk.X, pady=(0, 10))
        
        # İlerleme çubuğu
        progress_frame = tk.Frame(progress_card, bg=self.colors['card_bg'])
        progress_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=250)
        self.progress_bar.pack(fill=tk.X, pady=(0, 8))
        
        self.progress_label = tk.Label(progress_frame, text="Hazır", 
                                      font=("SF Pro Display", 11),
                                      bg=self.colors['card_bg'], fg=self.colors['text_secondary'])
        self.progress_label.pack()
        
        # Durum kartı
        status_card = self.create_card(parent, "📋 Durum")
        status_card.pack(fill=tk.BOTH, expand=True)
        
        # Durum metni
        status_frame = tk.Frame(status_card, bg=self.colors['card_bg'])
        status_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
        
        self.status_text = scrolledtext.ScrolledText(
            status_frame, 
            height=8, 
            width=25,
            wrap=tk.WORD,
            font=("SF Mono", 10),
            bg=self.colors['card_bg'],
            fg=self.colors['text'],
            insertbackground=self.colors['primary'],
            selectbackground=self.colors['light'],
            relief=tk.FLAT,
            bd=1,
            highlightthickness=1,
            highlightcolor=self.colors['border'],
            highlightbackground=self.colors['border']
        )
        self.status_text.pack(fill=tk.BOTH, expand=True)
    
    def create_card(self, parent, title):
        """Kart bileşeni oluşturur"""
        card = tk.Frame(parent, bg=self.colors['card_bg'], relief=tk.FLAT, bd=0)
        
        # Kart başlığı
        title_label = tk.Label(card, text=title, 
                              font=("SF Pro Display", 14, "bold"),
                              bg=self.colors['card_bg'], fg=self.colors['text'])
        title_label.pack(pady=(15, 0))
        
        return card
    
    def load_file(self):
        """Dosyadan metin yükler"""
        file_path = filedialog.askopenfilename(
            title="Metin dosyası seçin",
            filetypes=[("Metin dosyaları", "*.txt"), ("Tüm dosyalar", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(1.0, content)
                    self.log_message(f"📁 Dosya yüklendi: {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Hata", f"Dosya yüklenirken hata oluştu: {e}")
    
    def get_typing_speed(self) -> tuple:
        """Slider değerine göre min_delay, max_delay hesaplar."""
        val = self.speed_var.get()
        # 0: 0.25-0.35 (en yavaş), 100: 0.005-0.01 (en hızlı)
        min_delay = 0.25 - (val / 100) * (0.25 - 0.005)
        max_delay = 0.35 - (val / 100) * (0.35 - 0.01)
        return (min_delay, max_delay)
    
    def get_error_frequency(self) -> int:
        """Seçilen hata sıklığını döndürür"""
        error_map = {
            "Yok": 0,
            "Düşük": 50,
            "Orta": 35,
            "Yüksek": 24
        }
        return error_map.get(self.error_var.get(), 0)
    
    def log_message(self, message: str):
        """Durum mesajı ekler"""
        timestamp = time.strftime("%H:%M:%S")
        self.status_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.status_text.see(tk.END)
        self.root.update_idletasks()
    
    def update_progress(self, current: int, total: int):
        """İlerleme çubuğunu günceller"""
        progress = (current / total) * 100 if total > 0 else 0
        self.progress_var.set(progress)
        self.progress_label.config(text=f"İlerleme: {current}/{total} (%{progress:.1f})")
        self.root.update_idletasks()
    
    def start_typing(self):
        """Yazım işlemini başlatır"""
        # Metni al
        text = self.text_area.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Uyarı", "Lütfen yazılacak metni girin!")
            return
        
        # Ayarları al
        self.typing_speed = self.get_typing_speed()
        self.error_frequency = self.get_error_frequency()
        self.text_to_type = text
        
        # UI'yi güncelle
        self.start_button.config(state="disabled", bg=self.colors['secondary'])
        self.stop_button.config(state="normal", bg=self.colors['danger'])
        self.resume_button.config(state="disabled", bg=self.colors['secondary'])
        self.text_area.config(state="disabled")
        
        # Yazım işlemini ayrı thread'de başlat
        self.is_running = True
        self.should_stop = False
        self.current_position = 0
        
        typing_thread = threading.Thread(target=self.type_text_thread, daemon=True)
        typing_thread.start()
        
        self.log_message("🚀 Yazım işlemi başlatıldı")
        self.log_message(f"⚡ Yazma hızı: {self.speed_var.get()}")
        self.log_message(f"🐛 Hata sıklığı: {self.error_var.get()}")
        self.log_message("⏹️ Durdurmak için 'Durdur' butonuna tıklayın veya ESC tuşuna basın")
    
    def stop_typing(self):
        """Yazım işlemini durdurur"""
        self.should_stop = True
        self.is_running = False
        
        # UI'yi güncelle
        self.start_button.config(state="normal", bg=self.colors['success'])
        self.stop_button.config(state="disabled", bg=self.colors['secondary'])
        self.resume_button.config(state="normal", bg=self.colors['warning'])
        self.text_area.config(state="normal")
        
        self.log_message("⏹️ Yazım işlemi durduruldu")
        # Thread güvenli şekilde sonlanmalı
        time.sleep(0.1)
    
    def resume_typing(self):
        """Yazma işlemini kaldığı yerden devam ettirir (3 saniye geri sayım ile)"""
        if self.is_running:
            return  # Zaten bir thread çalışıyorsa tekrar başlatma
        self.is_running = True
        self.should_stop = False
        self.start_button.config(state="disabled", bg=self.colors['secondary'])
        self.stop_button.config(state="normal", bg=self.colors['danger'])
        self.resume_button.config(state="disabled", bg=self.colors['secondary'])
        self.text_area.config(state="disabled")
        # 3 saniye geri sayım
        for i in range(3, 0, -1):
            self.root.after(0, lambda i=i: self.log_message(f"⏳ Devamdan sonra {i} saniye içinde hedef pencereye geçin..."))
            time.sleep(1)
        typing_thread = threading.Thread(target=self.type_text_thread, args=(self.current_position,), daemon=True)
        typing_thread.start()
        self.log_message("▶️ Yazım işlemi kaldığı yerden devam ediyor")
    
    def clear_text(self):
        """Metin alanını temizler"""
        self.text_area.delete(1.0, tk.END)
        self.status_text.delete(1.0, tk.END)
        self.progress_var.set(0)
        self.progress_label.config(text="Hazır")
        self.log_message("🗑️ Metin alanı temizlendi")
    
    def update_speed_label(self, event=None):
        val = self.speed_var.get()
        if val < 20:
            self.speed_label.config(text="Çok Yavaş", fg=self.colors['text_secondary'])
        elif val < 40:
            self.speed_label.config(text="Yavaş", fg=self.colors['text_secondary'])
        elif val < 60:
            self.speed_label.config(text="Orta hız", fg=self.colors['text_secondary'])
        elif val < 80:
            self.speed_label.config(text="Hızlı", fg=self.colors['text_secondary'])
        else:
            self.speed_label.config(text="Çok Hızlı", fg=self.colors['text_secondary'])
    
    def get_random_delay(self) -> float:
        """Seçilen hız aralığında rastgele gecikme döndürür"""
        min_delay, max_delay = self.typing_speed
        return random.uniform(min_delay, max_delay)
    
    def is_latin_alpha(self, char: str) -> bool:
        """Sadece İngilizce harfleri (a-z, A-Z) için True döndürür. Türkçe harfler, özel karakterler, noktalama, rakamlar, semboller, vs. False döner."""
        return len(char) == 1 and char in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    def get_random_typo(self, correct_char: str) -> str:
        """Yanlış harf üretir (sadece İngilizce harflerde). 'i' ve 'ı' harflerini asla karıştırmaz. Diğer karakterlerde asla hata yapmaz."""
        if not self.is_latin_alpha(correct_char):
            return correct_char
        # 'i' ve 'I' harfleri için asla 'ı' veya 'İ' üretme
        similar_chars = {
            'a': ['s', 'q', 'z'], 'b': ['v', 'g', 'n'], 'c': ['v', 'x', 'z'],
            'd': ['s', 'e', 'f'], 'e': ['w', 'r', 'd'], 'f': ['d', 'r', 'g'],
            'g': ['f', 't', 'h'], 'h': ['g', 'y', 'j'], 'i': ['u', 'o', 'k'],
            'j': ['h', 'u', 'k'], 'k': ['j', 'i', 'l'], 'l': ['k', 'o', 'p'],
            'm': ['n', 'j', 'k'], 'n': ['b', 'h', 'm'], 'o': ['i', 'p', 'l'],
            'p': ['o', 'l', ';'], 'q': ['w', 'a', 's'], 'r': ['e', 'd', 'f'],
            's': ['a', 'w', 'd'], 't': ['r', 'f', 'g'], 'u': ['y', 'h', 'j'],
            'v': ['c', 'b', 'g'], 'w': ['q', 's', 'e'], 'x': ['z', 'c', 'v'],
            'y': ['t', 'u', 'h'], 'z': ['a', 's', 'x'],
            'A': ['S', 'Q', 'Z'], 'B': ['V', 'G', 'N'], 'C': ['V', 'X', 'Z'],
            'D': ['S', 'E', 'F'], 'E': ['W', 'R', 'D'], 'F': ['D', 'R', 'G'],
            'G': ['F', 'T', 'H'], 'H': ['G', 'Y', 'J'], 'I': ['U', 'O', 'K'],
            'J': ['H', 'U', 'K'], 'K': ['J', 'I', 'L'], 'L': ['K', 'O', 'P'],
            'M': ['N', 'J', 'K'], 'N': ['B', 'H', 'M'], 'O': ['I', 'P', 'L'],
            'P': ['O', 'L', ';'], 'Q': ['W', 'A', 'S'], 'R': ['E', 'D', 'F'],
            'S': ['A', 'W', 'D'], 'T': ['R', 'F', 'G'], 'U': ['Y', 'H', 'J'],
            'V': ['C', 'B', 'G'], 'W': ['Q', 'S', 'E'], 'X': ['Z', 'C', 'V'],
            'Y': ['T', 'U', 'H'], 'Z': ['A', 'S', 'X']
        }
        if correct_char in similar_chars:
            return random.choice(similar_chars[correct_char])
        else:
            return correct_char
    
    def show_keyboard_layout_warning(self):
        pass
    
    def type_character(self, char: str) -> bool:
        """Her karakteri keyboard.write() ile, özel tuşları keyboard.send() ile yazar."""
        if self.should_stop:
            return False
        try:
            if char == '\n':
                keyboard.send('enter')
            elif char == '\t':
                keyboard.send('tab')
            elif char == ' ':
                keyboard.write(' ')
            else:
                keyboard.write(char)
            return True
        except Exception as e:
            self.log_message(f"❌ Karakter yazılırken hata: {e}")
            return False
    
    def simulate_typo(self, correct_char: str) -> bool:
        """Yazım hatası simüle eder (sadece İngilizce harflerde)"""
        if not self.is_latin_alpha(correct_char):
            return self.type_character(correct_char)
        # Yanlış harf yaz
        wrong_char = self.get_random_typo(correct_char)
        if not self.type_character(wrong_char):
            return False
        time.sleep(random.uniform(0.1, 0.2))
        keyboard.send('backspace')
        time.sleep(random.uniform(0.05, 0.1))
        return self.type_character(correct_char)
    
    def advanced_typo(self, text, idx):
        """Gelişmiş hata simülasyonu uygular. Sadece Latin harflerinde."""
        char = text[idx]
        if not self.is_latin_alpha(char):
            self.type_character(char)
            return
        typo_types = ["wrong_char", "skip", "double", "swap"]
        typo_probs = [0.9, 0.03, 0.04, 0.03]  # %90 yanlış harf, diğerleri çok nadir
        typo_type = np.random.choice(typo_types, p=typo_probs)
        # Yanlış harf
        if typo_type == "wrong_char":
            wrong_char = self.get_random_typo(char)
            self.type_character(wrong_char)
            time.sleep(random.uniform(0.1, 0.2))
            keyboard.send('backspace')
            time.sleep(random.uniform(0.05, 0.1))
            self.type_character(char)
        # Harf atlama (sonra geri dönüp ekle)
        elif typo_type == "skip":
            if idx + 1 < len(text) and self.is_latin_alpha(text[idx+1]):
                self.type_character(text[idx+1])
                time.sleep(random.uniform(0.05, 0.1))
                keyboard.send('left')
                time.sleep(random.uniform(0.05, 0.1))
                self.type_character(char)
                time.sleep(random.uniform(0.05, 0.1))
                keyboard.send('right')
            else:
                self.type_character(char)
        # Çift basma (harfi iki kez yazıp birini silme)
        elif typo_type == "double":
            self.type_character(char)
            time.sleep(random.uniform(0.05, 0.1))
            self.type_character(char)
            time.sleep(random.uniform(0.05, 0.1))
            keyboard.send('backspace')
        # Yer değiştirme (iki harfin yerini değiştirip düzeltme)
        elif typo_type == "swap":
            if idx + 1 < len(text) and self.is_latin_alpha(text[idx+1]):
                self.type_character(text[idx+1])
                time.sleep(random.uniform(0.05, 0.1))
                self.type_character(char)
                time.sleep(random.uniform(0.05, 0.1))
                keyboard.send('left')
                keyboard.send('left')
                keyboard.send('delete')
                time.sleep(random.uniform(0.05, 0.1))
                self.type_character(text[idx+1])
                keyboard.send('right')
            else:
                self.type_character(char)
    
    def on_speed_change(self, event=None):
        """Hız combobox'ı değiştiğinde anında hız ayarını günceller"""
        self.typing_speed = self.get_typing_speed()
    
    def focus_target_window(self):
        """Hedef pencereyi odaklar (platforma göre, güvenli ve sağlam)."""
        title = self.target_title_var.get().strip()
        if not title:
            messagebox.showerror("Hedef Pencere Gerekli", "Lütfen yazı yazılacak pencerenin başlığını girin!")
            raise Exception("Hedef pencere başlığı girilmedi.")
        sys_platform = platform.system()
        if sys_platform == "Windows" and gw:
            try:
                windows = gw.getWindowsWithTitle(title)
                if windows:
                    win = windows[0]
                    win.activate()
            except Exception as e:
                self.log_message(f"Pencere odaklama hatası (Windows): {e}")
        elif sys_platform == "Darwin":
            # AppleScript ile pencere odaklama
            script = f'''osascript -e 'tell application "System Events" to set frontmost of the first process whose windows contains (window 1 whose name contains "{title}") to true' '''
            try:
                subprocess.call(script, shell=True)
            except Exception as e:
                self.log_message(f"Pencere odaklama hatası (macOS): {e}")
        else:
            self.log_message("Pencere odaklama sadece Windows ve macOS'ta tam desteklenir.")
    
    def get_active_window_title(self):
        sys_platform = platform.system()
        if sys_platform == "Windows" and gw:
            try:
                win = gw.getActiveWindow()
                if win:
                    return win.title
            except Exception:
                return None
        elif sys_platform == "Darwin":
            try:
                import subprocess
                # Hem uygulama adı hem pencere başlığı alınmaya çalışılsın
                script = 'osascript -e "tell application \"System Events\" to get name of (process 1 where frontmost is true)"'
                app_name = subprocess.check_output(script, shell=True).decode('utf-8').strip()
                script2 = 'osascript -e "tell application \"System Events\" to get value of attribute \"AXTitle\" of window 1 of (process 1 where frontmost is true)"'
                try:
                    win_title = subprocess.check_output(script2, shell=True).decode('utf-8').strip()
                except Exception:
                    win_title = ''
                return f"{app_name} {win_title}".strip()
            except Exception:
                return None
        return None
    
    def type_text_thread(self, start_index=0):
        if start_index == 0:
            messagebox.showinfo(
                "Odak Uyarısı",
                "Yazmaya başladığınızda, metin sadece ilk seçtiğiniz pencereye yazılacaktır. Başka bir pencereye geçerseniz yazı o anda aktif olan pencereye gider. Yazma işlemi bitene veya Durdur'a basana kadar bu pencereyi kapatmayın!"
            )
        text = self.text_to_type
        alphabetic_count = 0
        typo_words = set()
        if start_index == 0:
            for i in range(5, 0, -1):
                if self.should_stop:
                    return
                self.root.after(0, lambda: self.log_message(f"⏰ {i} saniye sonra başlayacak..."))
                time.sleep(1)
            if self.should_stop:
                return
            try:
                self.focus_target_window()
            except Exception:
                return
            self.root.after(0, lambda: self.log_message("🚀 Yazım başlıyor!"))
        i = start_index
        while i < len(text):
            char = text[i]
            # Aktif pencere kontrolü (normalize, lower, strip)
            active_title = self.get_active_window_title()
            target_title = self.target_title_var.get().strip().lower()
            # Debug: aktif pencere başlığını loga yaz
            self.root.after(0, lambda at=active_title: self.log_message(f"[DEBUG] Aktif pencere başlığı: {at}"))
            if active_title and target_title and target_title not in active_title.strip().lower():
                self.root.after(0, lambda: messagebox.showwarning(
                    "Odak Değişti",
                    f"Yazma işlemi, hedef pencereden çıkıldığı için otomatik olarak durduruldu!\nAktif başlık: {active_title}"
                ))
                self.stop_typing()
                break
            if self.should_stop:
                self.root.after(0, lambda: self.log_message("⏹️ Yazım işlemi durduruldu."))
                break
            self.current_position = i
            self.typing_speed = self.get_typing_speed()
            # Hata simülasyonu: sadece İngilizce harflerde, kelime başına en fazla 1 kez, her 30-50 harfte bir
            if self.is_latin_alpha(char):
                alphabetic_count += 1
                word = self.get_current_word(text, i)
                if (
                    word not in typo_words and
                    alphabetic_count % random.randint(30, 50) == 0
                ):
                    self.root.after(0, lambda: self.log_message(f"🐛 Yanlış harf simülasyonu: '{char}' karakteri için"))
                    # Yanlış harf yaz
                    wrong_char = self.get_random_typo(char)
                    self.type_character(wrong_char)
                    time.sleep(random.uniform(0.1, 0.2))
                    keyboard.send('backspace')
                    time.sleep(random.uniform(0.05, 0.1))
                    # Doğru harfi yaz
                    self.type_character(char)
                    typo_words.add(word)
                    if i % 10 == 0 or i == len(text) - 1:
                        self.root.after(0, lambda: self.update_progress(i + 1, len(text)))
                    if char in ".,;:!?":
                        time.sleep(random.uniform(0.15, 0.25))
                    elif char == " ":
                        time.sleep(random.uniform(0.08, 0.15))
                    else:
                        delay = self.get_random_delay()
                        time.sleep(delay)
                    i += 1
                    continue
            # Diğer tüm karakterler doğrudan ve bozulmadan yazılır
            self.type_character(char)
            if i % 10 == 0 or i == len(text) - 1:
                self.root.after(0, lambda: self.update_progress(i + 1, len(text)))
            if char in ".,;:!?":
                time.sleep(random.uniform(0.15, 0.25))
            elif char == " ":
                time.sleep(random.uniform(0.08, 0.15))
            else:
                delay = self.get_random_delay()
                time.sleep(delay)
            i += 1
        if not self.should_stop:
            self.root.after(0, lambda: self.log_message(f"✅ Yazım tamamlandı! {len(text)} karakter yazıldı."))
        
        # Yazım işlemi bittiğinde UI'yi normal duruma getir
        self.root.after(0, lambda: self.reset_ui_after_typing())
    
    def reset_ui_after_typing(self):
        """Yazım işlemi bittikten sonra UI'yi normal duruma getirir"""
        self.start_button.config(state="normal", bg=self.colors['success'])
        self.stop_button.config(state="disabled", bg=self.colors['secondary'])
        self.resume_button.config(state="disabled", bg=self.colors['secondary'])
        self.text_area.config(state="normal")
        self.is_running = False
        self.should_stop = False

    def get_current_word(self, text, idx):
        """Verilen konumda kelimeyi döndürür"""
        start = idx
        end = idx
        while start > 0 and text[start-1].isalpha():
            start -= 1
        while end < len(text)-1 and text[end+1].isalpha():
            end += 1
        return text[start:end+1]

def main():
    """Ana fonksiyon"""
    root = tk.Tk()
    app = HumanTypingSimulatorGUI(root)
    
    # Pencere kapatıldığında temizlik
    def on_closing():
        if app.is_running:
            if messagebox.askokcancel("Çıkış", "Yazım işlemi devam ediyor. Çıkmak istediğinizden emin misiniz?"):
                app.stop_typing()
                root.destroy()
        else:
            root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main() 