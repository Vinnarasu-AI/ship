import random
import time
import math
from datetime import datetime, timedelta
from typing import List, Dict
from shared.models import Shipment, Location, DisruptionEvent

class SimulationEngine:
    def __init__(self):
        self.shipments: Dict[str, Shipment] = {}
        self.events: List[DisruptionEvent] = []
        self.warehouses: Dict[str, Warehouse] = {}
        self.global_crisis_active = False
        self.start_time = datetime.now()
        self.current_time = self.start_time
        self.simulation_speed = 60 

    def add_shipment(self, shipment: Shipment):
        self.shipments[shipment.id] = shipment

    def inject_event(self, event: DisruptionEvent):
        self.events.append(event)
        
    def trigger_global_crisis(self):
        self.global_crisis_active = True
        event = DisruptionEvent(
            type="GLOBAL_SHUTDOWN",
            severity=1.0,
            location=Location(lat=0, lon=0, name="Global"),
            radius_km=1e7,
            description="Global Logistics Shutdown protocol active."
        )
        self.events.append(event)

    def calculate_distance(self, loc1: Location, loc2: Location):
        # Basic Euclidean distance for simulation purposes
        return math.sqrt((loc1.lat - loc2.lat)**2 + (loc1.lon - loc2.lon)**2)

    def step(self, dt_seconds: float):
        """Advance the simulation by dt_seconds."""
        self.current_time += timedelta(seconds=dt_seconds * self.simulation_speed)
        
        for ship_id, ship in self.shipments.items():
            if ship.status == 'ARRIVED':
                continue

            # Move towards destination
            dx = ship.destination.lat - ship.current_location.lat
            dy = ship.destination.lon - ship.current_location.lon
            dist = math.sqrt(dx**2 + dy**2)

            if dist < 0.01:
                ship.status = 'ARRIVED'
                ship.current_location = ship.destination
                continue

            # Base speed based on transport mode
            speeds = {'ship': 0.001, 'truck': 0.005, 'air': 0.02}
            speed = speeds.get(ship.transport_mode, 0.005)

            # Check for events affecting this shipment
            impact = 1.0
            ship.weather_severity = 0.0
            ship.traffic_level = 0.0
            
            for event in self.events:
                dist_to_event = self.calculate_distance(ship.current_location, event.location)
                if dist_to_event < 0.5: # 0.5 units radius
                    impact *= (1.0 - event.severity * 0.8)
                    if event.type == 'WEATHER':
                        ship.weather_severity = max(ship.weather_severity, event.severity)
                    if event.type == 'TRAFFIC':
                        ship.traffic_level = max(ship.traffic_level, event.severity)
                    if event.type == 'DEMAND_SPIKE':
                        # High demand increases fuel/shipping costs in simulation
                        ship.fuel_rate *= 1.5
                    if event.type == 'ROUTE_FAILURE':
                        # Completely blocks movement if inside radius
                        impact = 0.0
                        ship.status = 'DELAYED'

            # Update position
            move_step = speed * impact * (dt_seconds / 10.0)
            ship.current_location.lat += (dx / dist) * move_step
            ship.current_location.lon += (dy / dist) * move_step
            
            # Update metrics
            ship.fuel_rate = 10.0 + random.uniform(0, 5) * (1.0 if ship.status != 'DELAYED' else 0.5)
            
            # Simple heuristic for risk score
            ship.risk_score = (ship.weather_severity * 0.5 + ship.traffic_level * 0.3 + (0.2 if ship.status == 'DELAYED' else 0.0))

    def get_state(self):
        return {
            "timestamp": self.current_time.isoformat(),
            "shipments": {sid: s.dict() for sid, s in self.shipments.items()},
            "events": [e.dict() for e in self.events]
        }
