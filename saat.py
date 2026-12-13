#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Boşlukta Duran Saat
Zamanı yiyen en ciddi program.
"""

import time
import random
import sys

# gizli not: bazen sesler duyulmaz ama hep vardır
FIKIRLER = [
    "Zaman durdu. Ya da sen durdun. Fark etmez.",
    "Bu süre zarfında 47 kere 'acaba' dedin. Ben saydım.",
    "Evren genişliyor. Sen ise oturuyorsun. İkisi de geçerli.",
    "Saat tik tak yapmadı çünkü ben yasakladım.",
    "Bekledin. İşte bu kadar. Tebrikler, hiçbir şey başardın."
]

def boslukta_bekle():
    print("Boşlukta duran saat başlatılıyor...")
    print("Lütfen ekrana bakın. Bu çok önemli.")
    
    sure = random.randint(3, 12)
    for i in range(sure):
        print(".", end="", flush=True)
        time.sleep(0.8)
    
    print("\n\n[SİSTEM MESAJI]")
    print(random.choice(FIKIRLER))
    print("\nProgram sonlandı. Zamanınızı yediğim için özür dilerim. Ya da dilemem.")

if __name__ == "__main__":
    try:
        boslukta_bekle()
    except KeyboardInterrupt:
        print("\n\nDurduruldun. Ama zaman durmadı. İronik.")
        sys.exit(0)
