import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# veriyi yükle
data = pd.read_csv('cleaned_fitbit_data.csv')

# Normalizasyon
scaler = StandardScaler()
features = ['TotalSteps', 'VeryActiveMinutes', 'FairlyActiveMinutes', 'LightlyActiveMinutes', 'SedentaryMinutes', 'Calories']
scaled_features = scaler.fit_transform(data[features])

# K-Means modelini oluştur (K=2)
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
data['Cluster'] = kmeans.fit_predict(scaled_features)

# Kümeleri mantıklı isimlerle eşleştir
cluster_means = data.groupby('Cluster')['TotalSteps'].mean()
if cluster_means[0] > cluster_means[1]:
    name_map = {0: 'Aktif Kullanıcılar', 1: 'Pasif Kullanıcılar'}
else:
    name_map = {1: 'Aktif Kullanıcılar', 0: 'Pasif Kullanıcılar'}
data['Profil'] = data['Cluster'].map(name_map)

# Algoritmanın bulduğu merkezleri (Z-skoru ölçeğinde) alıyoruz
centroids_scaled = kmeans.cluster_centers_

# Bu merkezleri gerçek değerlere (adım, kalori vb.) geri dönüştürüyoruz
centroids_real = scaler.inverse_transform(centroids_scaled)

# GRAFİK OLUŞTURMA
plt.figure(figsize=(12, 7))

# Tüm veri noktalarını çiz
sns.scatterplot(data=data, x='TotalSteps', y='Calories', hue='Profil', palette='viridis', s=70, alpha=0.6)

# MERKEZLERİ ÇİZ
plt.scatter(centroids_real[:, 0], centroids_real[:, 5], 
            c='red', marker='X', s=300, linewidths=3,
            label='Küme Merkezleri (Centroids)', edgecolors='white')

plt.title('Akıllı Saat Verileri: Kullanıcı Hareketlilik Segmentasyonu (K-Means)', fontsize=15)
plt.xlabel('Günlük Toplam Adım Sayısı', fontsize=12)
plt.ylabel('Yakılan Kalori', fontsize=12)
plt.legend(title='Kullanıcı Profili', loc='upper left')
plt.grid(True, linestyle='--', alpha=0.5)

# Grafiği kaydet ve göster
plt.savefig('kullanici_segmentasyonu_grafigi.png')
plt.show()