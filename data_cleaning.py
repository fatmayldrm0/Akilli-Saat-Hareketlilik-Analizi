import pandas as pd
import os

# klasör yolları
path1 = r'archive/mturkfitbit_export_3.12.16-4.11.16/Fitabase Data 3.12.16-4.11.16/dailyActivity_merged.csv'
path2 = r'archive/mturkfitbit_export_4.12.16-5.12.16/Fitabase Data 4.12.16-5.12.16/dailyActivity_merged.csv'

# dosya okuma
df1 = pd.read_csv(path1)
df2 = pd.read_csv(path2)

print(f"1. Klasördeki veri sayısı: {len(df1)}")
print(f"2. Klasördeki veri sayısı: {len(df2)}")

# Verileri Birleştirme 
df = pd.concat([df1, df2], ignore_index=True)
print(f"Toplam birleştirilmiş veri sayısı: {len(df)}")

# Eksik veri kontrolü 
print("\n--- Eksik Veri Analizi ---")
print(df.isnull().sum())

# Mantıksal temizlik (Adımı 100'den küçük veya kalorisi 500'den az olanları eliyoruz)
df_cleaned = df[(df['TotalSteps'] > 100) & (df['Calories'] > 500)]

# Analiz için önemli sütunların seçimi
features = ['TotalSteps', 'VeryActiveMinutes', 'FairlyActiveMinutes', 'LightlyActiveMinutes', 'SedentaryMinutes', 'Calories']
df_final = df_cleaned[features]

# veriyi kaydet
df_final.to_csv('cleaned_fitbit_data.csv', index=False)
print("\nVeriler başarıyla birleştirildi, temizlendi ve 'cleaned_fitbit_data.csv' olarak kaydedildi!")