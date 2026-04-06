import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { MapContainer, TileLayer, Marker, Popup, Polyline } from 'react-leaflet';
import { ShieldAlert, Navigation } from 'lucide-react';
import axios from 'axios';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix leaflet icon issue in react
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
    iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon-2x.png',
    iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png',
    shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png',
});

function GuardianApp() {
  const [locations, setLocations] = useState(["Library", "Academic_Block_1"]);
  const [start, setStart] = useState("Library");
  const [end, setEnd] = useState("Academic_Block_1");
  const [routeInfo, setRouteInfo] = useState(null);

  useEffect(() => {
    // We could fetch locations from /api/locations but the coordinate DB in api.py uses specific names
    const coordDbKeys = ["Library", "Academic_Block_1", "Academic_Block_2", "Mess", "Gym", "Hostel_Aibaan", "Sports_Complex"];
    setLocations(coordDbKeys);
    fetchRoute("Library", "Academic_Block_1");
  }, []);

  const fetchRoute = async (s, e) => {
    try {
      const res = await axios.post('http://localhost:8000/api/guardian/route', { start_node: s, end_node: e });
      setRouteInfo(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleRoute = () => {
    fetchRoute(start, end);
  };

  return (
    <div className="section-container" style={{ padding: '4rem 10%', display: 'flex', flexDirection: 'column', gap: '2rem', background: 'linear-gradient(rgba(10,10,10,0.85), rgba(10,10,10,0.85)), url("https://images.unsplash.com/photo-1595526114035-0d45ed16cfbf?w=1920&q=80")', backgroundSize: 'cover', backgroundAttachment: 'fixed', backgroundPosition: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%' }}>
        <ShieldAlert size={48} color="var(--color-guardian)" />
        <div>
          <h2 style={{ fontSize: '3rem', margin: 0 }}>Guardian</h2>
          <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Secure GPS Navigation & Route Analysis</p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: '2rem', width: '100%', flexWrap: 'wrap' }}>
        
        <motion.div 
          className="glass-card" 
          style={{ flex: 1, minWidth: '300px', borderLeft: '4px solid var(--color-guardian)' }}
          initial={{ x: -50, opacity: 0 }}
          whileInView={{ x: 0, opacity: 1 }}
          viewport={{ once: true }}
        >
          <h3 style={{ marginBottom: '1.5rem', color: 'var(--color-guardian)' }}>Route Configurator</h3>
          
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <select 
              className="btn" 
              style={{ background: 'rgba(0,0,0,0.5)', width: '100%', textAlign: 'left' }}
              value={start}
              onChange={(e) => setStart(e.target.value)}
            >
              {locations.map(loc => <option key={loc} value={loc}>{loc}</option>)}
            </select>
            <select 
              className="btn" 
              style={{ background: 'rgba(0,0,0,0.5)', width: '100%', textAlign: 'left' }}
              value={end}
              onChange={(e) => setEnd(e.target.value)}
            >
              {locations.map(loc => <option key={loc} value={loc}>{loc}</option>)}
            </select>
            
            <button className="btn" style={{ background: 'var(--color-guardian)', color: 'black', marginTop: '1rem' }} onClick={handleRoute}>
              <Navigation size={18} style={{ marginRight: '8px', verticalAlign: 'middle' }}/>
              Generate Secure Route
            </button>
          </div>

          {routeInfo && (
            <div style={{ marginTop: '2rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1rem' }}>
                <div>
                  <p style={{ color: 'var(--text-secondary)', margin: 0 }}>💡 Illumination Score</p>
                  <h1 style={{ color: 'var(--color-guardian)', margin: 0, fontSize: '3rem' }}>{routeInfo.lumi_val}%</h1>
                </div>
                <div>
                  <p style={{ color: 'var(--text-secondary)', margin: 0 }}>👥 Social Presence</p>
                  <h1 style={{ color: 'var(--color-guardian)', margin: 0, fontSize: '3rem' }}>{routeInfo.social_val}%</h1>
                </div>
              </div>
            </div>
          )}
        </motion.div>

        <motion.div 
          className="glass-card" 
          style={{ flex: 2, minWidth: '400px', padding: '1rem', height: '450px', overflow: 'hidden' }}
          initial={{ x: 50, opacity: 0 }}
          whileInView={{ x: 0, opacity: 1 }}
          viewport={{ once: true }}
        >
          {routeInfo ? (
            <MapContainer 
              key={`${routeInfo.start}-${routeInfo.end}`}
              center={routeInfo.start} 
              zoom={16} 
              style={{ height: '100%', width: '100%', borderRadius: '16px' }}
            >
              <TileLayer
                url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
                attribution='Tiles &copy; Esri'
              />
              <Marker position={routeInfo.start}>
                <Popup>Start: {start}</Popup>
              </Marker>
              <Marker position={routeInfo.end}>
                <Popup>End: {end}</Popup>
              </Marker>
              <Polyline positions={[routeInfo.start, routeInfo.end]} color="var(--color-guardian)" weight={5} opacity={0.8} />
            </MapContainer>
          ) : (
            <div style={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>Loading Map...</div>
          )}
        </motion.div>

      </div>
    </div>
  );
}

export default GuardianApp;
