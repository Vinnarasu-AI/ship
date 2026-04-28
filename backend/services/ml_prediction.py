import joblib
import pandas as pd
import os
import numpy as np

class MLPredictionService:
    def __init__(self):
        self.model_path = "ml/models/disruption_regressor.joblib"
        self.model = None
        if os.path.exists(self.model_path):
            self.model = joblib.load(self.model_path)
        else:
            print(f"Warning: Model not found at {self.model_path}. Using fallback scoring.")

    def predict_risk(self, shipment_data: dict) -> float:
        if not self.model:
            # Fallback heuristic if model isn't trained yet
            return min(1.0, shipment_data.get('weather_severity', 0) * 0.7 + shipment_data.get('traffic_level', 0) * 0.3)

        # Prepare features matching the trainer
        features = [
            shipment_data.get('lat', 0),
            shipment_data.get('lon', 0),
            shipment_data.get('fuel_rate', 10),
            shipment_data.get('traffic_level', 0),
            shipment_data.get('weather_severity', 0),
            50, # warehouse_inventory_level dummy
            0.1, # port_congestion_level dummy
            0.9, # supplier_reliability_score dummy
            20, # iot_temperature dummy
            0.1  # fatigue_monitoring_score dummy
        ]
        
        try:
            X = pd.DataFrame([features], columns=[
                "vehicle_gps_latitude", "vehicle_gps_longitude", "fuel_consumption_rate",
                "traffic_congestion_level", "weather_condition_severity", "warehouse_inventory_level",
                "port_congestion_level", "supplier_reliability_score", "iot_temperature",
                "fatigue_monitoring_score"
            ])
            prediction = self.model.predict(X)[0]
            return float(np.clip(prediction, 0, 1))
        except Exception as e:
            print(f"Prediction error: {e}")
            return 0.5
