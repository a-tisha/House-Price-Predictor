import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error, mean_absolute_error, r2_score
import os

# 1. Load the data
df = pd.read_csv('data/houses.csv')

# 2. Split data into Features (X) and Target (y)
# We use the features that had high correlation in your heatmap!
X = df[['LotArea', 'OverallQual', 'YearBuilt', 'GrLivArea', 'FullBath', 'GarageCars']]
y = df['SalePrice']

# 3. Train-Test Split (80% to learn, 20% to test its knowledge)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Initialize and Train the Model
print("--- Training the AI 'Brain' ---")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate the Model (The 'Exam')
predictions = model.predict(X_test)
rmse = root_mean_squared_error(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print(f"✅ Training Complete!")
print(f"📊 Accuracy Score (R2): {r2:.4f}") # 1.0 is perfect
print(f"📉 Average Error (MAE): ${mae:.2f}")

# 6. Save the Model to your 'models' folder
if not os.path.exists('models'):
    os.makedirs('models')

joblib.dump(model, 'models/house_model.pkl')
print("💾 Model saved as 'models/house_model.pkl'")