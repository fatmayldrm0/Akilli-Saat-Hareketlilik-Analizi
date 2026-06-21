# ⌚ Akıllı Saat Verileri ile Günlük Hareketlilik Analizi

Bu proje, akıllı saatlerden elde edilen kullanıcı verilerini analiz ederek günlük hareketlilik kalıplarını ve kullanıcı segmentlerini ortaya çıkarmayı amaçlayan uçtan uca bir veri bilimi çalışmasıdır. Veri temizleme adımlarından başlayarak makine öğrenmesi (kümeleme) modelleriyle kullanıcı davranışları analiz edilmiş ve sonuçlar görselleştirilmiştir.

---

## 🛠️ Kullanılan Teknolojiler ve Kütüphaneler

Proje kapsamında Python veri bilimi ekosisteminin en güçlü araçları kullanılmıştır:

* **Dil:** Python 3.x
* **Veri Manipülasyonu:** `pandas`, `numpy`
* **Makine Öğrenmesi (Clustering):** `scikit-learn` (K-Means, StandardScaler)
* **Veri Görselleştirme:** `matplotlib`, `seaborn`

---

## 📊 Öne Çıkan Bulgular & Analiz

Yapılan kümeleme (clustering) analizi sonucunda, kullanıcıların hareketlilik düzeylerine göre temel segmentler belirlenmiştir:
1. **Pasif Grup:** Günlük adım sayısı ve aktif süresi düşük, sedanter yaşam eğilimindeki kullanıcılar.
2. **Aktif Grup:** Spor yapan, kalori yakımı ve yüksek yoğunluklu aktivite süresi zirvede olan kullanıcılar.

---

## 💻 Nasıl Çalıştırılır?

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn