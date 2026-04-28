import React from 'react';
import { MapContainer, TileLayer, Marker, Popup, Polyline } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix for default marker icons in Leaflet + React
import icon from 'leaflet/dist/images/marker-icon.png';
import iconShadow from 'leaflet/dist/images/marker-shadow.png';

let DefaultIcon = L.icon({
    iconUrl: icon,
    shadowUrl: iconShadow,
    iconSize: [25, 41],
    iconAnchor: [12, 41]
});
L.Marker.prototype.options.icon = DefaultIcon;

interface Location {
  lat: number;
  lon: number;
  name: string;
}

interface Shipment {
  id: string;
  status: string;
  transport_mode: string;
  risk_score: number;
  current_location: Location;
  origin: Location;
  destination: Location;
  eta: string;
}

interface MapComponentProps {
  shipments: Shipment[];
}

const MapComponent: React.FC<MapComponentProps> = ({ shipments }) => {
  return (
    <MapContainer 
        center={[20, 0]} 
        zoom={2} 
        style={{ height: '100%', width: '100%', background: '#111' }}
        scrollWheelZoom={true}
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      {shipments.map((ship) => (
        <React.Fragment key={ship.id}>
           <Marker position={[ship.current_location.lat, ship.current_location.lon]}>
             <Popup>
               <strong>{ship.id}</strong><br />
               Status: {ship.status}<br />
               Transport: {ship.transport_mode}<br />
               Risk: {(ship.risk_score * 100).toFixed(0)}%
             </Popup>
           </Marker>
           <Polyline 
             positions={[
               [ship.origin.lat, ship.origin.lon],
               [ship.current_location.lat, ship.current_location.lon],
               [ship.destination.lat, ship.destination.lon]
             ]}
             color={ship.risk_score > 0.5 ? 'red' : 'blue'}
             weight={2}
             dashArray="5, 10"
           />
        </React.Fragment>
      ))}
    </MapContainer>
  );
};

export default MapComponent;
