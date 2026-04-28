from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict
import uvicorn
import os
import sys
import random
from datetime import datetime
from enum import Enum

# Add project root to sys.path for direct execution
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from simulation.engine import SimulationEngine
from shared.models import Shipment, Location, DisruptionEvent
from backend.services.ml_prediction import MLPredictionService
from backend.services.live_data_service import LiveDataService
from datetime import datetime
from enum import Enum

class SystemMode(str, Enum):
    LIVE = "LIVE"
    SIMULATION = "SIMULATION"

app = FastAPI(title="Professional Logistics Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

from backend.services.explanation_service import AIExplanationService

# System State
current_mode = SystemMode.SIMULATION
engine = SimulationEngine()
ml_service = MLPredictionService()
live_service = LiveDataService()
exp_service = AIExplanationService()

@app.get("/system/mode")
def get_mode():
    return {"mode": current_mode}

@app.post("/system/toggle-mode")
def toggle_mode(mode: SystemMode):
    global current_mode
    current_mode = mode
    return {"status": "mode_updated", "new_mode": current_mode}

@app.get("/shipment/lifecycle/{shipment_id}")
def get_lifecycle(shipment_id: str):
    if shipment_id not in engine.shipments: return {"error": "Not found"}
    return {
        "id": shipment_id,
        "history": [
            {"stage": "ORDERED", "time": "2024-04-20T10:00:00Z"},
            {"stage": "PICKUP", "time": "2024-04-21T08:30:00Z"},
            {"stage": "IN_TRANSIT", "time": datetime.now().isoformat()}
        ]
    }

@app.get("/warehouse/status")
def get_warehouses():
    return [
        {"id": "WH-MUMBAI", "stock": 85, "capacity": 100, "status": "OPTIMAL"},
        {"id": "WH-TOKYO", "stock": 12, "capacity": 100, "status": "LOW_STOCK"},
        {"id": "WH-NY", "stock": 45, "capacity": 100, "status": "OPTIMAL"}
    ]

@app.post("/simulation/global-crisis")
def global_crisis():
    engine.trigger_global_crisis()
    return {"status": "GLOBAL_CRISIS_ACTIVATED"}

@app.get("/analytics/cost-time-risk")
def get_tradeoffs():
    return [
        {"route": "Cheapest", "cost": 1200, "time": 15, "risk": 0.2},
        {"route": "Fastest", "cost": 5000, "time": 3, "risk": 0.5},
        {"route": "Safest", "cost": 3000, "time": 8, "risk": 0.05}
    ]

@app.on_event("startup")
async def startup_event():
    india_hubs = [
        Location(lat=19.0760, lon=72.8777, name="Mumbai, IN"),
        Location(lat=28.6139, lon=77.2090, name="Delhi, IN"),
        Location(lat=13.0827, lon=80.2707, name="Chennai, IN")
    ]
    global_hubs = [
        Location(lat=40.7128, lon=-74.0060, name="New York, US"),
        Location(lat=51.5074, lon=-0.1278, name="London, UK"),
        Location(lat=35.6895, lon=139.6917, name="Tokyo, JP"),
        Location(lat=1.3521, lon=103.8198, name="Singapore"),
        Location(lat=-33.8688, lon=151.2093, name="Sydney, AU")
    ]
    
    for i in range(12):
        origin = random.choice(india_hubs)
        dest = random.choice(global_hubs)
        s = Shipment(
            id=f"PRIME-{500+i}",
            origin=origin,
            destination=dest,
            current_location=Location(lat=origin.lat, lon=origin.lon, name=origin.name),
            transport_mode=random.choice(['ship', 'air']),
            status='IN_TRANSIT',
            lifecycle_stage='IN_TRANSIT',
            eta=datetime.now()
        )
        engine.add_shipment(s)

@app.get("/shipments")
def get_shipments():
    for ship in engine.shipments.values():
        data = {
            'lat': ship.current_location.lat,
            'lon': ship.current_location.lon,
            'fuel_rate': ship.fuel_rate,
            'traffic_level': ship.traffic_level,
            'weather_severity': ship.weather_severity
        }
        ship.risk_score = ml_service.predict_risk(data)
        ship.explanation = exp_service.explain_risk(data)
        ship.lifecycle_stage = "IN_TRANSIT"
    return engine.get_state()["shipments"]

@app.get("/events")
def get_events():
    return engine.get_state()["events"]

@app.post("/simulate/step")
def step_simulation(seconds: float = 10.0):
    engine.step(seconds)
    return {"status": "success", "time": engine.current_time.isoformat()}

@app.post("/simulate/event")
def inject_event(event: DisruptionEvent):
    engine.inject_event(event)
    return {"status": "event_injected", "event": event}

@app.post("/optimize/{shipment_id}")
def optimize_shipment(shipment_id: str):
    if shipment_id not in engine.shipments:
        return {"error": "Shipment not found"}
    
    ship = engine.shipments[shipment_id]
    decision = "CONTINUE"
    description = "Risk levels within operational parameters."

    if ship.risk_score > 0.8:
        decision = "REROUTE_CRITICAL"
        ship.status = "DELAYED"
        description = "CRITICAL: Rerouting to secondary regional port due to high disruption score."
    elif ship.risk_score > 0.5:
        decision = "SWITCH_TRANSPORT_AIR"
        ship.transport_mode = "air"
        description = "MEDIUM: Upgrading to Air Freight to ensure SLA compliance."
    
    return {
        "id": shipment_id, 
        "decision": decision, 
        "action": f"Action: {decision}",
        "description": description
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
