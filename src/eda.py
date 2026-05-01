import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# 1. Load the data you just created
df = pd.read_csv('data/houses.csv')

# 2. Check for missing values (Cleaning)
print("--- Checking for Missing Data ---")
print(df.isnull().sum()) # Should be all zeros since we generated it! 

# 3. Create a Correlation Heatmap
# This shows which features drive the price up or down [cite: 207]
plt.figure(figsize=(10, 8))
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Feature Correlation with Sale Price')
plt.savefig('images/correlation_heatmap.png') # Saves the chart!
print("✅ Saved: images/correlation_heatmap.png")

# 4. Create a Scatter Plot (Living Area vs Price)
# This helps us see if there are any 'Outliers' [cite: 257, 261]
plt.figure(figsize=(8, 6))
sns.scatterplot(x='GrLivArea', y='SalePrice', data=df)
plt.title('Living Area vs House Price')
plt.savefig('images/area_vs_price.png')
print("✅ Saved: images/area_vs_price.png")

plt.show() # This will pop up the windows with your charts