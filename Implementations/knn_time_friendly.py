import numpy as np

def knn_hesapla(H, sorgu):
    n = H.shape[0]
    if n <= 2:
        raise RuntimeError("VERİ_SETİ_YETERSİZ")
    
    
    k = int(np.round(np.sqrt(n)))
    if k % 2 == 0: k += 1
    
    koordinatlar = H[:, :2]
    mesafeler = np.sqrt(np.sum((koordinatlar - sorgu)**2, axis=1)) #2 sütunlu koordiantlar dizisinden 2 sütunlu sorguyu çıkar
                                                                    #koordinatların karesini al ve satır bazında toplayıp karekökünü al
    
    en_yakinlarin_indeksleri = np.argpartition(mesafeler, k)[:k] #en küçük k elemanı bul ve ilk k sıraya yerleştir. sıralama önemsiz.
                                                                 #sonrasında ilk k taneyi döndür. bunu yaparak knn_scratch kodundaki for döngüsünden kurtulduk
                                                                 #o for döngüsünde bütün elemanlardan hem en küçük k taneyi buluyorduk hem de tamamını sıralıyorduk
                                                                 #burada ise en küçük k taneyi bulup bütün verileri tek tek sıralamayla uğraşmıyoruz
    en_yakinlarin_siniflari = H[en_yakinlarin_indeksleri, 2]
    
    aGrup = np.sum(en_yakinlarin_siniflari == 1)
    bGrup = np.sum(en_yakinlarin_siniflari == 2)
    
    if aGrup > bGrup:
        return f"{sorgu} sorgusu a grubuna ait bir veridir"
    else:
        return f"{sorgu} sorgusu b grubuna ait bir veridir"
    
