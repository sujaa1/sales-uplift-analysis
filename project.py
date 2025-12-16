import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Load dataset
file_path = r"C:\dwdm\zepto_v1.xlsx"
data = pd.read_excel(file_path)

# 1️⃣ Remove duplicate rows
data.drop_duplicates(inplace=True)

# 2️⃣ Handle missing values
# Fill numeric columns with median, categorical with mode
for col in data.columns:
    if data[col].dtype in ['int64', 'float64']:
        data[col].fillna(data[col].median(), inplace=True)
    else:
        data[col].fillna(data[col].mode()[0], inplace=True)

# 3️⃣ Normalize numeric columns (scaling between 0 and 1)
scaler = MinMaxScaler()
numeric_cols = data.select_dtypes(include=['int64', 'float64']).columns
data[numeric_cols] = scaler.fit_transform(data[numeric_cols])

# 4️⃣ Introduce new column: "sales_uplifted"
# Rule: If discountPercent > 0 and discountedSellingPrice < mrp → sales uplifted
data['sales_uplifted'] = ((data['discountPercent'] > 0) & 
                          (data['discountedSellingPrice'] < data['mrp'])).astype(int)

# 5️⃣ Display cleaned dataset summary
print("✅ Data Cleaning Completed!")
print(f"Rows after cleaning: {len(data)}")
print(data.head())

# 6️⃣ Save cleaned dataset
data.to_excel("cleaned_zepto_v1.xlsx", index=False)
print("📁 Cleaned file saved as 'cleaned_zepto_v1.xlsx'")
