import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  Shield, AlertTriangle, Truck, Ship, Plane, 
  Settings, Activity, Plus, Box, Database, TrendingUp, Zap
} from 'lucide-react';
import { ResponsiveContainer, AreaChart, Area } from 'recharts';
import MapComponent from './MapComponent';
import AIExplanationPanel from './AIExplanationPanel';
import TradeoffRadar from './TradeoffRadar';

const API_BASE = 'http://localhost:8000';

// Interfaces (Shared)
interface Location { lat: number; lon: number; name: string; }
interface Shipment {
  id: string; status: string; transport_mode: string; risk_score: number;
  current_location: Location; origin: Location; destination: Location;
  eta: string; fuel_rate: number; traffic_level: number; weather_severity: number;
  explanation: any; lifecycle_stage: string;
}

function App() {
  const [shipments, setShipments] = useState<Record<string, Shipment>>({});
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [tradeoffs, setTradeoffs] = useState<any[]>([]);
  const [warehouses, setWarehouses] = useState<any[]>([]);
  const [mode, setMode] = useState<'LIVE' | 'SIMULATION'>('SIMULATION');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [shipsRes, tradeRes, whRes] = await Promise.all([
          axios.get(`${API_BASE}/shipments`),
          axios.get(`${API_BASE}/analytics/cost-time-risk`),
          axios.get(`${API_BASE}/warehouse/status`)
        ]);
        setShipments(shipsRes.data);
        setTradeoffs(tradeRes.data);
        setWarehouses(whRes.data);
      } catch (e) {}
    };

    const interval = setInterval(fetchData, 1000);
    return () => clearInterval(interval);
  }, []);

  const triggerCrisis = async () => {
    await axios.post(`${API_BASE}/simulation/global-crisis`);
  };

  const selectedShipment = selectedId ? shipments[selectedId] : null;

  return (
    <div className="enterprise-layout">
      <header className="header">
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Activity color="var(--accent-blue)" size={28} />
          <h2 style={{ letterSpacing: '2px', fontWeight: 800 }}>PRIME LOGISTICS OS v4.0</h2>
        </div>
        <div style={{ display: 'flex', gap: '1rem' }}>
          <button className="btn-secondary" style={{ borderColor: 'var(--danger)', color: 'var(--danger)' }} onClick={triggerCrisis}>Global Crisis Protocol</button>
          <div className="mode-badge mode-sim">Enterprise Sandbox</div>
        </div>
      </header>

      <nav className="nav-sidebar">
        <div className="professional-card" style={{ marginBottom: '2rem', textAlign: 'center' }}>
           <p className="stat-label">Global Stock Health</p>
           <div className="stat-value">94.8%</div>
        </div>

        <h3>Active Fleet</h3>
        <div style={{ overflowY: 'auto', maxHeight: '500px' }}>
          {Object.values(shipments).map((ship) => (
            <div 
              key={ship.id} 
              className={`professional-card ${selectedId === ship.id ? 'active-card' : ''}`}
              onClick={() => setSelectedId(ship.id)}
              style={{ cursor: 'pointer', borderLeft: ship.risk_score > 0.5 ? '4px solid var(--danger)' : '' }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem' }}>
                <strong>{ship.id}</strong>
                <span className={ship.risk_score > 0.5 ? 'text-danger' : ''}>{(ship.risk_score * 100).toFixed(0)}% Risk</span>
              </div>
              <div style={{ fontSize: '0.7rem', color: 'var(--text-dim)', marginTop: '0.3rem' }}>{ship.origin.name} → {ship.destination.name}</div>
            </div>
          ))}
        </div>
      </nav>

      <main className="main-view">
        <MapComponent shipments={Object.values(shipments)} />
        
        {/* Lifecycle Overlay */}
        {selectedShipment && (
          <div style={{ position: 'absolute', top: '20px', left: '20px', right: '20px', background: 'rgba(17, 20, 29, 0.85)', backdropFilter: 'blur(10px)', padding: '1rem', borderRadius: '12px', border: '1px solid var(--border-dim)', zIndex: 1000 }}>
             <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
               <div>
                  <h4 style={{ margin: 0 }}>{selectedShipment.id} Lifecycle</h4>
                  <p style={{ margin: 0, fontSize: '0.75rem', color: 'var(--text-dim)' }}>Transit optimized via SmartRouting™</p>
               </div>
               <div style={{ display: 'flex', gap: '2rem' }}>
                  <div style={{ textAlign: 'center' }}> <p className="stat-label">Cost</p> <strong>$12,400</strong> </div>
                  <div style={{ textAlign: 'center' }}> <p className="stat-label">ETA</p> <strong>2d 14h</strong> </div>
               </div>
             </div>
             <div style={{ display: 'flex', marginTop: '1rem', gap: '2px' }}>
                <div style={{ flex: 1, height: '4px', background: 'var(--success)' }}></div>
                <div style={{ flex: 1, height: '4px', background: 'var(--success)' }}></div>
                <div style={{ flex: 1, height: '4px', background: 'var(--accent-blue)' }}></div>
                <div style={{ flex: 1, height: '4px', background: '#333' }}></div>
             </div>
          </div>
        )}
      </main>

      <aside className="analytics-panel">
        <h3>AI Intelligence</h3>
        <AIExplanationPanel explanation={selectedShipment?.explanation} />

        <h3 style={{ marginTop: '2rem' }}>Route Tradeoffs</h3>
        <div className="professional-card">
           <TradeoffRadar data={tradeoffs} />
           <p style={{ fontSize: '0.7rem', color: 'var(--text-dim)', textAlign: 'center' }}>Correlation: Risk Index vs Logistical Cost</p>
        </div>

        <h3>Warehouse Intelligence</h3>
        <div className="nav-group">
           {warehouses.map(wh => (
              <div key={wh.id} style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.75rem', fontSize: '0.8rem' }}>
                 <span><Database size={12} /> {wh.id}</span>
                 <span style={{ color: wh.status === 'LOW_STOCK' ? 'var(--danger)' : 'var(--success)' }}>{wh.stock}% utilized</span>
              </div>
           ))}
        </div>
      </aside>
    </div>
  );
}

export default App;
