import joblib
import pandas as pd

# 1. Load the saved model (the brain)
model = joblib.load('models/house_model.pkl')

print("--- 🏠 House Price Predictor Simulation ---")
print("Enter the property details to get an estimated price:")

# 2. Get input from the user
# Note: Use numbers similar to your dataset (e.g., Area between 800-4000)
area = float(input("Enter Living Area (sq ft): "))
quality = int(input("Enter Overall Quality (1-10): "))
year = int(input("Enter Year Built: "))
lot = float(input("Enter Lot Area (sq ft): "))
bath = int(input("Enter Number of Full Baths: "))
garage = int(input("Enter Garage Capacity (cars): "))

# 3. Format the input for the model
user_input = pd.DataFrame({
    'LotArea': [lot],
    'OverallQual': [quality],
    'YearBuilt': [year],
    'GrLivArea': [area],
    'FullBath': [bath],
    'GarageCars': [garage]
})

# 4. Make the prediction
prediction = model.predict(user_input)

print(f"\n--- 💰 Prediction Result ---")
print(f"The estimated value of this house is: ${prediction[0]:,.2f}")