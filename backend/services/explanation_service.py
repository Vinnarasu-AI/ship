from typing import Dict, List
from shared.models import AIExplanation

class AIExplanationService:
    @staticmethod
    def explain_risk(shipment_data: dict) -> AIExplanation:
        weather = shipment_data.get('weather_severity', 0)
        traffic = shipment_data.get('traffic_level', 0)
        fuel = shipment_data.get('fuel_rate', 10)
        
        # Heuristic weighing for "Explainability"
        total = weather + traffic + (fuel/100)
        if total == 0: total = 1
        
        weights = {
            "Weather Impact": f"{(weather/total * 100):.1f}%",
            "Traffic Congestion": f"{(traffic/total * 100):.1f}%",
            "Fuel Efficiency": f"{( (fuel/100)/total * 100):.1f}%"
        }
        
        reasons = []
        decision = "Maintain Route"
        
        if weather > 0.6:
            reasons.append("Severe weather front detected on upcoming route coordinates.")
            decision = "Transport Switch Recommended (Air)"
        if traffic > 0.7:
            reasons.append("High maritime/road congestion causing significant ETA variation.")
            decision = "Dynamic Reroute Required"
        if fuel > 45:
            reasons.append("Anomalous fuel consumption rate suggests equipment strain.")

        if not reasons:
            reasons.append("All metrics within nominal operational bounds.")

        return AIExplanation(
            decision=decision,
            reasoning=reasons,
            feature_weights=weights
        )
