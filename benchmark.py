
import time
import psutil
import os
import numpy as np
import gc # RAM'i temizlemek için
from Implementations import knn_ram_friendly, knn_scratch, knn_time_friendly
from data_generator import uret

def benchmark(algoritma, veri_seti, sorgu, alg_adi):
    gc.collect() 
    process = psutil.Process(os.getpid())
    
    baslangic_ram = process.memory_info().rss / (1024 * 1024)
    baslangic_zamani = time.perf_counter()
    
    algoritma(veri_seti, sorgu)
    
    bitis_zamani = time.perf_counter()
    bitis_ram = process.memory_info().rss / (1024 * 1024)
    
    print(f"--- {alg_adi} ---")
    print(f"Süre: {bitis_zamani - baslangic_zamani:.4f} saniye")
    print(f"RAM Farkı: {max(0, bitis_ram - baslangic_ram):.2f} MB\n")

print("ÜÇ FARKLI KNN ALGORİTMASI YAKLAŞIMININ BENCHMARKI\n\n")
print("Bu program 10 milyon veri içren veri.npy dosyası bilgisayarınızda yoksa üretecektir")
onay = input("kabul ediyorsanız e yazın\n")
if onay == "e":
    H = uret()
    sorgu = [5, 2]

    benchmark(knn_ram_friendly.knn_hesapla, H, sorgu, "RAM FRİENDLY KNN SONUCU:")
    benchmark(knn_scratch.knn_hesapla, H, sorgu, "KNN SCRATCH SONUCU:")
    benchmark(knn_time_friendly.knn_hesapla, H, sorgu, "TIME FRİENDLY KNN SONUCU:")
else:
    exit()