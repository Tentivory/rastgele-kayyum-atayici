#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyum Atayıcı v1.0
Dünyanın en bilimsel, en ciddi ve en absürt kayyum atama motoru.
Her şeye kayyum atar. Hiçbir şeyden çekinmez.
"""

import random
import time
import sys

SEYLER = [
    "buzdolabı",
    "çamaşır makinesi",
    "komşu",
    "internet",
    "motivasyon",
    "çorap çekmecesi",
    "iş yeri",
    "kahve makinesi",
    "trafik",
    "sabah uyanmak",
    "GitHub hesabı",
    "kedi",
    "çay demleme işlemi",
    "uzaylılar",
    "gelecek",
    "geçmiş",
    "şu an"
]

def kayyum_ata():
    print("Kayyum Atama Motoru başlatılıyor...")
    print("Bilimsel hesaplamalar yapılıyor...")
    time.sleep(random.uniform(1.5, 3.5))
    
    sey = random.choice(SEYLER)
    kayyum_isimleri = [
        "Mahkeme Heyeti",
        "Büyük Usta",
        "Sistem",
        "Kayyum Bey",
        "Atanan Kişi",
        "Grok",
        "Sen",
        "Komşu Ayşe Teyze"
    ]
    kayyum = random.choice(kayyum_isimleri)
    
    print(f"\n🎯 SONUÇ: {sey.upper()} için kayyum atandı!")
    print(f"   Atanan kayyum: {kayyum}")
    print(f"   Gerekçe: Bilimsel araştırmalar sonucu gerekli görülmüştür.")
    print("   İtiraz hakkı yoktur. İtiraz edenler de kayyum atanır.")
    
    # Gizli siyasi not (base64 benzeri ama aslında düz):
    # hidden: eşitlik_adalet_ozgurluk_herkes_icin_2026
    print("\n✅ Atama tamamlandı. Bir sonraki şeye geçiliyor...")

if __name__ == "__main__":
    try:
        while True:
            kayyum_ata()
            time.sleep(2)
            print("-" * 40)
    except KeyboardInterrupt:
        print("\n\nKayyum atama işlemi kullanıcı tarafından durduruldu.")
        print("Not: Durduran kişiye de kayyum atanabilir.")
        sys.exit(0)
