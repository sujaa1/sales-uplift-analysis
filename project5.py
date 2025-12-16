import pandas as pd
from sklearn.linear_model import LogisticRegression

# -----------------------------
# 1️⃣ Load cleaned dataset
# -----------------------------
file_path = r"C:\dwdm\zepto-cleaned_data.xlsx"
data = pd.read_excel(file_path)

# -----------------------------
# 2️⃣ Define treatment
# -----------------------------
# Customers who got a discount
data['treatment'] = (data['discountPercent'] > 0).astype(int)

# -----------------------------
# 3️⃣ Correct target column
# -----------------------------
# Convert 'sales uplift(y/n)' to 0/1
# Handles 'y', 'Y', 'yes', 'n', 'N', 'no', 1, 0
def convert_to_binary(x):
    if str(x).strip().lower() in ['y', 'yes', '1']:
        return 1
    else:
        return 0

data['sales_uplift'] = data['sales uplift(y/n)'].apply(convert_to_binary)
print("🔹 Target class distribution:")
print(data['sales_uplift'].value_counts())

# -----------------------------
# 4️⃣ Check if we have 2 classes
# -----------------------------
if len(data['sales_uplift'].unique()) < 2:
    raise ValueError("⚠️ Not enough classes in target for uplift modeling. Cannot train model.")

# -----------------------------
# 5️⃣ Select numeric features for uplift modeling
# -----------------------------
features = ['mrp', 'discountPercent', 'availableQuantity', 'discountedSellingPrice', 'weightInGms']
features = [f for f in features if f in data.columns]  # keep only existing columns

X = data[features]
y = data['sales_uplift']

# -----------------------------
# 6️⃣ Train Logistic Regression model
# -----------------------------
uplift_model = LogisticRegression(max_iter=1000)
uplift_model.fit(X, y)

# -----------------------------
# 7️⃣ Predict uplift probability
# -----------------------------
data['uplift_prob'] = uplift_model.predict_proba(X)[:, 1]

# -----------------------------
# 8️⃣ Show sample results
# -----------------------------
print("🔹 Sample Uplift Predictions:")
print(data[['discountPercent', 'sales_uplift', 'uplift_prob']].head(909))

# -----------------------------
# 9️⃣ Save results
# -----------------------------
output_path = r"C:\dwdm\zepto_uplift_model.xlsx"
data.to_excel(output_path, index=False)
print(f"\n✅ Uplift modeling completed. File saved at: {output_path}")
