import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Load cleaned dataset
# -----------------------------
file_path = r"C:\dwdm\zepto-cleaned_data.xlsx"
data = pd.read_excel(file_path)

# -----------------------------
# 2️⃣ Ensure target column exists
# -----------------------------
if 'sales uplift(y/n)' not in data.columns:
    raise ValueError("Dataset must contain 'sales uplift(y/n)' column as target")

# -----------------------------
# 3️⃣ Prepare features (X) and target (y)
# -----------------------------
X = data.drop(columns=['sales uplift(y/n)'])
y = data['sales uplift(y/n)']

# One-hot encode categorical columns
categorical_cols = X.select_dtypes(include=['object']).columns
X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

# -----------------------------
# 4️⃣ Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# 5️⃣ Train Decision Tree Classifier
# -----------------------------
dt = DecisionTreeClassifier(criterion='entropy', max_depth=5, random_state=42)
dt.fit(X_train, y_train)

# Predict on test set
y_pred = dt.predict(X_test)

# -----------------------------
# 6️⃣ Evaluation
# -----------------------------
print("🔹 Decision Tree Classification Report:\n")
print(classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# -----------------------------
# 7️⃣ Plot Decision Tree
# -----------------------------
plt.figure(figsize=(16,8))
plot_tree(
    dt,
    filled=True,
    feature_names=X.columns,
    class_names=['No Uplift', 'Uplift'],
    fontsize=10
)
plt.title("Decision Tree for Sales Uplift Prediction")
plt.show()

# -----------------------------
# 8️⃣ Save predictions (optional)
# -----------------------------
data['predicted_uplift'] = dt.predict(X)
output_path = r"C:\dwdm\zepto_DT_predictions.xlsx"
data.to_excel(output_path, index=False)
print(f"\n✅ Decision tree predictions saved at: {output_path}")
