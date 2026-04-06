import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, Clock } from 'lucide-react';
import axios from 'axios';

function WashWatchApp() {
  const [hostels, setHostels] = useState([]);
  const [selectedHostel, setSelectedHostel] = useState("");
  const [data, setData] = useState(null);

  useEffect(() => {
    axios.get('http://localhost:8000/api/hostels')
      .then(res => {
          setHostels(res.data.hostels);
          if (res.data.hostels.length > 0) setSelectedHostel(res.data.hostels[0]);
      })
      .catch(err => console.log(err));
  }, []);

  useEffect(() => {
    if (selectedHostel) {
        axios.get(`http://localhost:8000/api/laundry/${selectedHostel}`)
            .then(res => setData(res.data))
            .catch(err => console.log(err));
    }
  }, [selectedHostel]);

  return (
    <div className="section-container" style={{ padding: '4rem 10%', background: 'linear-gradient(rgba(16,28,24,0.9), rgba(10,10,10,0.9)), url("https://images.unsplash.com/photo-1562774053-701939374585?w=1920&q=80")', backgroundSize: 'cover', backgroundAttachment: 'fixed', backgroundPosition: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%', marginBottom: '2rem' }}>
        <Clock size={48} color="var(--color-wash)" />
        <div>
          <h2 style={{ fontSize: '3rem', margin: 0 }}>Wash-Watch</h2>
          <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Advanced Laundry Tracking</p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: '2rem', width: '100%', flexWrap: 'wrap', marginBottom: '2rem' }}>
         <motion.div className="glass-card" style={{ flex: 1, minWidth: '250px' }}>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>Select Hostel</p>
            <select className="btn" style={{ width: '100%', background: 'rgba(0,0,0,0.5)' }} value={selectedHostel} onChange={e => setSelectedHostel(e.target.value)}>
                {hostels.map(h => <option key={h} value={h}>{h}</option>)}
            </select>
         </motion.div>

         {data && (
             <motion.div className="glass-card" style={{ flex: 2, minWidth: '300px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', borderLeft: '4px solid var(--color-wash)' }}>
                <div>
                    <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Current Busy Probability</p>
                    <h1 style={{ fontSize: '3.5rem', color: 'var(--color-wash)', margin: 0 }}>{data.busy_score}%</h1>
                </div>
                <div style={{ maxWidth: '250px' }}>
                    <p style={{ color: data.status_type === 'error' ? '#ff4b4b' : data.status_type === 'warning' ? '#ffb700' : '#4CAF50', fontWeight: 'bold' }}>
                        {data.advice}
                    </p>
                </div>
             </motion.div>
         )}
      </div>

      {data && (
          <div style={{ width: '100%', display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(180px, 1fr))', gap: '1rem' }}>
              {data.machines.map((m, i) => (
                  <motion.div 
                    key={m.ID} 
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    transition={{ delay: i * 0.05 }}
                    viewport={{ once: true }}
                    style={{ 
                        background: 'rgba(255,255,255,0.03)', 
                        padding: '1.5rem', 
                        borderRadius: '16px',
                        borderTop: `4px solid ${m.Status === 'Occupied' ? '#ff4b4b' : 'var(--color-wash)'}`,
                        textAlign: 'center'
                    }}
                  >
                      <h4 style={{ color: 'white', margin: '0 0 0.5rem 0' }}>{m.ID}</h4>
                      <p style={{ color: m.Status === 'Occupied' ? '#ff4b4b' : 'var(--color-wash)', fontWeight: 'bold', margin: '0 0 0.5rem 0' }}>
                          {m.Status === 'Occupied' ? '⏳ Occupied' : '✅ Free'}
                      </p>
                      <p style={{ color: 'var(--text-secondary)', fontSize: '0.85rem', margin: 0 }}>
                          {m['Time Left'] > 0 ? `${m['Time Left']} mins left` : 'Available Now'}
                      </p>
                  </motion.div>
              ))}
          </div>
      )}
    </div>
  );
}

export default WashWatchApp;
