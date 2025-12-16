import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

file_path = r"C:\dwdm\zepto-cleaned_data.xlsx"
data = pd.read_excel(file_path)


numeric_cols = [
    'availableQuantity', 
    'quantity-b', 
    'price_per_unit-b', 
    'selling price', 
    'discountPercent', 
    'quantity-a', 
    'price per unit-a', 
    'discountedSellingPrice', 
    'sales uplift(%)'
]

X = data[numeric_cols].fillna(0)  # Handle any missing values

# -----------------------------
# 3️⃣ Scale numeric data
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_scaled = np.nan_to_num(X_scaled)

# -----------------------------
# 4️⃣ Apply K-Means clustering
# -----------------------------
kmeans = KMeans(n_clusters=3, random_state=42)
data['cluster'] = kmeans.fit_predict(X_scaled)

# -----------------------------
# 5️⃣ View cluster counts
# -----------------------------
print("🔹 Cluster counts:")
print(data['cluster'].value_counts())

# -----------------------------
# 6️⃣ Scatter plot: availableQuantity vs sales uplift(%)
# -----------------------------
plt.figure(figsize=(8,5))
plt.scatter(X_scaled[:, 0], X_scaled[:, 8], c=data['cluster'], cmap='viridis')
plt.title("Customer Clusters: Quantity vs Sales Uplift")
plt.xlabel('availableQuantity')
plt.ylabel('sales uplift(%)')
plt.show()

# -----------------------------
# 7️⃣ Save clustered dataset
# -----------------------------
output_path = r"C:\dwdm\zepto_clustered_data.xlsx"
data.to_excel(output_path, index=False)
print(f"\n✅ Clustering completed. File saved at: {output_path}")
