import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# -----------------------------
# 1️⃣ Load cleaned dataset
# -----------------------------
file_path = r"C:\dwdm\zepto-cleaned_data.xlsx"
data = pd.read_excel(file_path)

# -----------------------------
# 2️⃣ Ensure required columns exist
# -----------------------------
required_cols = {'customer_id', 'Category', 'quantity-a'}
if not required_cols.issubset(data.columns):
    raise ValueError(f"Dataset must contain {required_cols}")

# -----------------------------
# 3️⃣ Create customer-category matrix
# -----------------------------
basket = data.groupby(['customer_id', 'Category'])['quantity-a'].sum().unstack(fill_value=0)

# Convert quantities to 1/0 (True if purchased)
basket = basket.applymap(lambda x: 1 if x > 0 else 0)

# -----------------------------
# 4️⃣ Filter out very rare categories (optional but improves results)
# -----------------------------
basket = basket.loc[:, basket.sum(axis=0) >= 5]  # keep categories bought by ≥5 customers

# -----------------------------
# 5️⃣ Apply Apriori algorithm
# -----------------------------
frequent_itemsets = apriori(basket, min_support=0.01, use_colnames=True)  # 1% support

if frequent_itemsets.empty:
    print("⚠️ No frequent itemsets found. Try lowering min_support further or reducing sparsity")
else:
    # -----------------------------
    # 6️⃣ Generate association rules
    # -----------------------------
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
    print("🔹 Top Association Rules:")
    print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(10))

    # -----------------------------
    # 7️⃣ Save rules to Excel
    # -----------------------------
    output_path = r"C:\dwdm\zepto_association_rules.xlsx"
    rules.to_excel(output_path, index=False)
    print(f"\n✅ Association rules saved at: {output_path}")
