import pandas as pd
import numpy as np
import os

# Create the 'data' directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# 1. Setup random seed for consistent results
np.random.seed(42)

# 2. Generate 500 fake houses
n_houses = 500

data = {
    'LotArea': np.random.randint(500, 5000, n_houses),          # Square feet
    'OverallQual': np.random.randint(1, 11, n_houses),         # Quality 1-10
    'YearBuilt': np.random.randint(1950, 2024, n_houses),      # Age of house
    'GrLivArea': np.random.randint(800, 4000, n_houses),       # Living area
    'FullBath': np.random.randint(1, 4, n_houses),             # Number of bathrooms
    'GarageCars': np.random.randint(0, 4, n_houses),           # Garage capacity
}

# 3. Create a mathematical formula for the 'SalePrice' 
# In real life, price = (Area * 150) + (Quality * 20000) - (Age * 500)
df = pd.DataFrame(data)
df['SalePrice'] = (df['GrLivArea'] * 150) + (df['OverallQual'] * 25000) + \
                  (df['FullBath'] * 10000) + np.random.normal(0, 5000, n_houses)

# 4. Save it to your 'data' folder
df.to_csv('data/houses.csv', index=False)

print("✅ Success! 'houses.csv' has been created in your data folder.")
print(df.head()) # Show the first 5 rows