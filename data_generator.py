import numpy as np
import os

def uret(n = 10_000_000):
    if os.path.exists("veri.npy"):
        return np.load("veri.npy")

    np.random.seed(42)
    x = np.random.randint(1, 11, n)
    y = np.random.randint(1, 11, n)
    sinif = np.random.randint(1, 3, n)
    
    H = np.column_stack((x, y, sinif)).astype(np.float64)
    
    np.save("veri.npy", H)

    dosya_boyutu = os.path.getsize("veri.npy") / (1024 * 1024)
    
    print(f"{n} satırlık veri 'veri.npy' olarak kaydedildi. Boyut: {H.shape}, Dosya Boyutu:{dosya_boyutu:.2f} MB\n\n")
    return H