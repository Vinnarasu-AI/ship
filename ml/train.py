import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, accuracy_score
import joblib
import os

def train_models():
    if not os.path.exists("data/training_data.csv"):
        print("Data not found. Run data_generator.py first.")
        return

    df = pd.read_csv("data/training_data.csv")
    
    # Features & Targets
    feature_cols = [
        "vehicle_gps_latitude", "vehicle_gps_longitude", "fuel_consumption_rate",
        "traffic_congestion_level", "weather_condition_severity", "warehouse_inventory_level",
        "port_congestion_level", "supplier_reliability_score", "iot_temperature",
        "fatigue_monitoring_score"
    ]
    
    X = df[feature_cols]
    y_score = df["disruption_likelihood_score"]
    y_class = df["risk_classification"]
    
    # Regression model for Score
    X_train, X_test, y_train, y_test = train_test_split(X, y_score, test_size=0.2, random_state=42)
    
    regressor = xgb.XGBRegressor(objective='reg:squarederror', n_estimators=100)
    regressor.fit(X_train, y_train)
    
    preds = regressor.predict(X_test)
    print(f"Regression MAE: {mean_absolute_error(y_test, preds):.4f}")
    
    # Save model
    os.makedirs("ml/models", exist_ok=True)
    joblib.dump(regressor, "ml/models/disruption_regressor.joblib")
    print("Model saved to ml/models/disruption_regressor.joblib")

if __name__ == "__main__":
    train_models()
