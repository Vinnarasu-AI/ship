import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(n_samples=5000):
    data = []
    start_date = datetime(2024, 1, 1)
    
    for i in range(n_samples):
        timestamp = start_date + timedelta(hours=i % 24, days=i // 24)
        
        # Features
        lat = np.random.uniform(-90, 90)
        lon = np.random.uniform(-180, 180)
        fuel_rate = np.random.uniform(5, 50)
        traffic = np.random.uniform(0, 1)
        weather = np.random.uniform(0, 1)
        inventory = np.random.uniform(10, 100)
        port_congestion = np.random.uniform(0, 1)
        supplier_reliability = np.random.uniform(0.5, 1)
        fatigue_score = np.random.uniform(0, 1)
        temp = np.random.uniform(-20, 40)
        
        # Heuristic targets (the "Label")
        # Disruption is likely if weather is bad, congestion is high, or fatigue is high
        disruption_score = (weather * 0.4 + port_congestion * 0.3 + fatigue_score * 0.2 + np.random.normal(0, 0.1))
        disruption_score = np.clip(disruption_score, 0, 1)
        
        delay_prob = np.clip(disruption_score * 1.2 + np.random.normal(0, 0.05), 0, 1)
        
        # Classification
        if disruption_score > 0.8:
            risk_class = "CRITICAL"
        elif disruption_score > 0.5:
            risk_class = "HIGH"
        elif disruption_score > 0.2:
            risk_class = "MEDIUM"
        else:
            risk_class = "LOW"
            
        data.append({
            "timestamp": timestamp,
            "vehicle_gps_latitude": lat,
            "vehicle_gps_longitude": lon,
            "fuel_consumption_rate": fuel_rate,
            "traffic_congestion_level": traffic,
            "weather_condition_severity": weather,
            "warehouse_inventory_level": inventory,
            "port_congestion_level": port_congestion,
            "supplier_reliability_score": supplier_reliability,
            "iot_temperature": temp,
            "fatigue_monitoring_score": fatigue_score,
            "loading_unloading_time": np.random.uniform(1, 10),
            "handling_equipment_availability": np.random.uniform(0, 1),
            "order_fulfillment_status": 1.0,
            "shipping_costs": np.random.uniform(500, 5000),
            "lead_time_days": np.random.randint(1, 30),
            "historical_demand": np.random.uniform(100, 1000),
            "cargo_condition_status": 1.0,
            "route_risk_level": np.random.uniform(0, 1),
            "customs_clearance_time": np.random.uniform(2, 48),
            "driver_behavior_score": np.random.uniform(0.7, 1.0),
            "eta_variation_hours": delay_prob * 24, # Target 
            "disruption_likelihood_score": disruption_score, # Target
            "delay_probability": delay_prob, # Target
            "risk_classification": risk_class, # Target
            "delivery_time_deviation": delay_prob * 10 # Target
        })
        
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_synthetic_data()
    df.to_csv("data/training_data.csv", index=False)
    print(f"Generated {len(df)} samples in data/training_data.csv")
