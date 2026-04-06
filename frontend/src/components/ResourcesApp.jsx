import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Activity } from 'lucide-react';
import axios from 'axios';

function ResourcesApp() {
  const [locations, setLocations] = useState([]);
  const [loc, setLoc] = useState("");
  const [hour, setHour] = useState(12);
  const [day, setDay] = useState("Monday");
  const [occupancy, setOccupancy] = useState(null);

  useEffect(() => {
    // Fetch locations
    axios.get('http://localhost:8000/api/locations')
      .then(res => {
        setLocations(res.data.locations);
        if (res.data.locations.length > 0) {
            setLoc(res.data.locations[0]);
        }
      })
      .catch(err => console.log(err));
  }, []);

  useEffect(() => {
    if (loc) {
      axios.post('http://localhost:8000/api/occupancy', { location: loc, hour, day })
        .then(res => {
            if(res.data.occupancy !== undefined) setOccupancy(res.data.occupancy);
        })
        .catch(err => console.log(err));
    }
  }, [loc, hour, day]);

  return (
    <div className="section-container" style={{ padding: '4rem 10%', background: 'linear-gradient(rgba(10,10,10,0.85), rgba(26,5,16,0.95)), url("https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=1920&q=80")', backgroundSize: 'cover', backgroundAttachment: 'fixed', backgroundPosition: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%', marginBottom: '2rem' }}>
        <Activity size={48} color="var(--color-occupancy)" />
        <div>
          <h2 style={{ fontSize: '3rem', margin: 0 }}>Resources</h2>
          <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Live Occupancy Forecasting</p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: '2rem', width: '100%', flexWrap: 'wrap' }}>
        <motion.div 
          className="glass-card" 
          style={{ flex: 1, minWidth: '300px', borderTop: '4px solid var(--color-occupancy)' }}
        >
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
            <div>
              <label style={{ color: 'var(--text-secondary)' }}>Select Facility</label>
              <select className="btn" style={{ width: '100%', background: 'rgba(0,0,0,0.5)', marginTop: '0.5rem' }} value={loc} onChange={e => setLoc(e.target.value)}>
                {locations.map(l => <option key={l} value={l}>{l}</option>)}
              </select>
            </div>
            
            <div>
              <label style={{ color: 'var(--text-secondary)' }}>Select Hour: {hour}:00</label>
              <input type="range" min="0" max="23" value={hour} onChange={e => setHour(parseInt(e.target.value))} style={{ width: '100%', marginTop: '0.5rem', accentColor: 'var(--color-occupancy)' }}/>
            </div>

            <div>
              <label style={{ color: 'var(--text-secondary)' }}>Select Day</label>
              <select className="btn" style={{ width: '100%', background: 'rgba(0,0,0,0.5)', marginTop: '0.5rem' }} value={day} onChange={e => setDay(e.target.value)}>
                {["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"].map(d => <option key={d} value={d}>{d}</option>)}
              </select>
            </div>
          </div>
        </motion.div>

        <motion.div 
          className="glass-card" 
          style={{ flex: 1, minWidth: '300px', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', textAlign: 'center' }}
        >
          {occupancy !== null ? (
            <>
              <h3 style={{ color: 'var(--text-secondary)', margin: 0 }}>Predicted Capacity</h3>
              <motion.h1 
                initial={{ scale: 0.8 }}
                animate={{ scale: 1 }}
                key={occupancy}
                style={{ fontSize: '6rem', margin: '1rem 0', color: occupancy > 75 ? '#ff4b4b' : 'var(--color-occupancy)' }}
              >
                {occupancy}%
              </motion.h1>
              {occupancy > 75 ? (
                <p style={{ color: '#ff4b4b', fontWeight: 'bold' }}>🚨 Peak capacity expected. Plan accordingly.</p>
              ) : (
                <p style={{ color: 'var(--color-occupancy)' }}>✅ Relatively empty. Perfect time to visit.</p>
              )}
            </>
          ) : <p>Loading model data...</p>}
        </motion.div>
      </div>
    </div>
  );
}

export default ResourcesApp;
