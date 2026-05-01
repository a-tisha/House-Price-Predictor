# House Price Prediction using Regression

## Project Overview
[cite_start]An end-to-end machine learning pipeline that predicts house sale prices using property and location features[cite: 4, 176].

## Tech Stack
* [cite_start]**Language:** Python [cite: 44]
* [cite_start]**Libraries:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn [cite: 45-49]
* [cite_start]**Models:** Random Forest Regressor [cite: 52]

## Results
* **Accuracy (R² Score):** 0.99
* **Mean Absolute Error (MAE):** ~$11,000
* [cite_start]**Key Drivers:** Living Area (GrLivArea) and Overall Quality (OverallQual) [cite: 396-397, 508-510].

## How to Run
1. Activate environment: `.venv\Scripts\activate`
2. Install libraries: `pip install -r requirements.txt`
3. Run prediction: `python src/predict.py`