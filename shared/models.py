from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

class Location(BaseModel):
    lat: float
    lon: float
    name: str

class RouteOption(BaseModel):
    id: str
    name: str # e.g., "Fastest", "Cheapest", "Safest"
    path: List[Location]
    cost: float
    estimated_days: float
    risk_index: float

class AIExplanation(BaseModel):
    decision: str
    reasoning: List[str]
    feature_weights: Dict[str, str] # e.g., {"weather": "40%"}

class Shipment(BaseModel):
    id: str
    origin: Location
    destination: Location
    current_location: Location
    transport_mode: str  # 'ship', 'truck', 'air'
    status: str  # 'IN_TRANSIT', 'DELAYED', 'COMPLETED'
    lifecycle_stage: str # 'ORDERED', 'IN_TRANSIT', 'CUSTOMS', 'DELIVERED'
    risk_score: float = 0.0
    eta: datetime
    fuel_rate: float = 0.0
    traffic_level: float = 0.0
    weather_severity: float = 0.0
    route_alternatives: List[RouteOption] = []
    explanation: Optional[AIExplanation] = None

class Warehouse(BaseModel):
    id: str
    location: Location
    stock_level: float # 0 to 100
    capacity: float
    last_updated: datetime

class DisruptionEvent(BaseModel):
    type: str 
    severity: float 
    location: Location
    radius_km: float
    description: str
