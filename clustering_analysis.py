import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import silhouette_score

data = pd.read_csv('cleaned_fitbit_data.csv')

# Normalizasyon
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)

print("--- K-Means Silhouette Analizi ---")
# k means(merkez tabanlı kümeleme algoritması)
for k in range(2, 6):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(scaled_data)
    score = silhouette_score(scaled_data, labels)
    print(f"K={k} için Silhouette Skoru: {score:.4f}")
    
# DBSCAN Uygulama(dbscan yoğunluk tabanlı kümeleme algoritması)
print("\n--- DBSCAN Analizi ---")
dbscan = DBSCAN(eps=0.5, min_samples=5)
db_labels = dbscan.fit_predict(scaled_data)
if len(set(db_labels)) > 1:
    db_score = silhouette_score(scaled_data, db_labels)
    print(f"DBSCAN Silhouette Skoru: {db_score:.4f}")