import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1️⃣ Load dataset with uplift predictions
# -----------------------------
file_path = r"C:\dwdm\zepto_uplift_model.xlsx"
data = pd.read_excel(file_path)

# Ensure purchase_date is datetime
data['purchase_date'] = pd.to_datetime(data['puchase date'], errors='coerce')

# -----------------------------
# 2️⃣ Effective Discount Ranges
# -----------------------------
bins = [0, 5, 10, 15, 20, 25, 50]
labels = ['0-5%', '5-10%', '10-15%', '15-20%', '20-25%', '25-50%']
data['discount_range'] = pd.cut(data['discountPercent'], bins=bins, labels=labels, include_lowest=True)

discount_effectiveness = data.groupby('discount_range')['sales_uplift'].mean().reset_index()
discount_effectiveness.columns = ['Discount Range', 'Average Uplift Probability']
print("🔹 Effective Discount Ranges:")
print(discount_effectiveness)

# Plot
plt.figure(figsize=(8,5))
sns.barplot(x='Discount Range', y='Average Uplift Probability', data=discount_effectiveness, palette='viridis')
plt.title("Effect of Discount Range on Sales Uplift")
plt.ylabel("Average Uplift Probability")
plt.xlabel("Discount Range")
plt.show()

# -----------------------------
# 3️⃣ Customer Responsiveness (by cluster if available)
# -----------------------------
if 'cluster' in data.columns:
    responsiveness = data.groupby('cluster')['uplift_prob'].mean().reset_index()
    responsiveness.columns = ['Customer Cluster', 'Average Uplift Probability']
    print("\n🔹 Customer Responsiveness by Cluster:")
    print(responsiveness)

    # Plot
    plt.figure(figsize=(8,5))
    sns.barplot(x='Customer Cluster', y='Average Uplift Probability', data=responsiveness, palette='coolwarm')
    plt.title("Customer Cluster Responsiveness")
    plt.ylabel("Average Uplift Probability")
    plt.xlabel("Cluster")
    plt.show()

# -----------------------------
# 4️⃣ Seasonal Patterns
# -----------------------------
data['month'] = data['purchase_date'].dt.month
seasonal = data.groupby('month')['sales_uplift'].mean().reset_index()
seasonal.columns = ['Month', 'Average Uplift Probability']
print("\n🔹 Seasonal Patterns:")
print(seasonal)

# Plot
plt.figure(figsize=(8,5))
sns.lineplot(x='Month', y='Average Uplift Probability', data=seasonal, marker='o')
plt.title("Seasonal Patterns of Sales Uplift")
plt.ylabel("Average Uplift Probability")
plt.xlabel("Month")
plt.xticks(range(1,13))
plt.show()

# -----------------------------
# 5️⃣ Sensitivity Analysis
# -----------------------------
# Discount Percent vs Uplift Probability
plt.figure(figsize=(8,5))
sns.scatterplot(x='discountPercent', y='uplift_prob', data=data, alpha=0.5)
plt.title("Discount Percent vs Predicted Uplift Probability")
plt.xlabel("Discount Percent")
plt.ylabel("Predicted Uplift Probability")
plt.show()

# Available Quantity vs Uplift Probability
if 'availableQuantity' in data.columns:
    plt.figure(figsize=(8,5))
    sns.scatterplot(x='availableQuantity', y='uplift_prob', data=data, alpha=0.5, color='orange')
    plt.title("Available Quantity vs Predicted Uplift Probability")
    plt.xlabel("Available Quantity")
    plt.ylabel("Predicted Uplift Probability")
    plt.show()

# -----------------------------
# 6️⃣ Save all analytics results
# -----------------------------
output_path = r"C:\dwdm\zepto_pattern_analysis.xlsx"
with pd.ExcelWriter(output_path) as writer:
    discount_effectiveness.to_excel(writer, sheet_name='Discount Effectiveness', index=False)
    if 'cluster' in data.columns:
        responsiveness.to_excel(writer, sheet_name='Customer Responsiveness', index=False)
    seasonal.to_excel(writer, sheet_name='Seasonal Patterns', index=False)
    data.to_excel(writer, sheet_name='Full Dataset', index=False)

print(f"\n✅ Pattern evaluation completed. Results saved at: {output_path}")
