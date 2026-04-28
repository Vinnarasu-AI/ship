import os
import requests
from dotenv import load_dotenv

load_dotenv()

class LiveDataService:
    def __init__(self):
        self.gmaps_key = os.getenv("GOOGLE_MAPS_API_KEY")
        self.weather_key = os.getenv("OPENWEATHER_API_KEY")
        self.news_key = os.getenv("NEWS_API_KEY")

    def get_real_route(self, origin: str, destination: str):
        """Fetches real route data from Google Maps API."""
        if not self.gmaps_key:
            return self._mock_route(origin, destination)
            
        url = f"https://maps.googleapis.com/maps/api/directions/json?origin={origin}&destination={destination}&key={self.gmaps_key}"
        res = requests.get(url).json()
        
        if res.get("status") == "OK":
            route = res["routes"][0]["overview_polyline"]["points"]
            leg = res["routes"][0]["legs"][0]
            return {
                "polyline": route,
                "distance_km": leg["distance"]["value"] / 1000,
                "duration_hrs": leg["duration"]["value"] / 3600,
                "start_location": leg["start_location"],
                "end_location": leg["end_location"]
            }
        return self._mock_route(origin, destination)

    def get_real_weather(self, lat: float, lon: float):
        """Fetches real-time weather severity."""
        if not self.weather_key:
            return 0.2 # low risk default
            
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={self.weather_key}"
        res = requests.get(url).json()
        
        if res.get("weather"):
            # Map weather codes to severity 0-1
            condition = res["weather"][0]["main"]
            severity_map = {"Rain": 0.4, "Snow": 0.7, "Extreme": 1.0, "Clear": 0.0, "Clouds": 0.1}
            return severity_map.get(condition, 0.2)
        return 0.2

    def _mock_route(self, origin: str, destination: str):
        # Mock logic for India to Global routing
        # India Approx Center: 20.5937, 78.9629
        return {
            "distance_km": 10000,
            "duration_hrs": 240,
            "start_location": {"lat": 20.59, "lng": 78.96},
            "end_location": {"lat": 40.71, "lng": -74.00}, # NY default
            "mocked": True
        }
