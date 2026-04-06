import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Activity } from 'lucide-react';
import axios from 'axios';

function GymApp() {
  const [data, setData] = useState(null);
  const [isSpotted, setIsSpotted] = useState(false);

  useEffect(() => {
    axios.get('http://localhost:8000/api/gym')
      .then(res => setData(res.data))
      .catch(err => console.log(err));
  }, []);

  return (
    <div className="section-container" style={{ padding: '4rem 10%', background: 'linear-gradient(rgba(10,10,10,0.9), rgba(10,10,10,0.9)), url("https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=1920&q=80")', backgroundSize: 'cover', backgroundAttachment: 'fixed', backgroundPosition: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%', marginBottom: '2rem' }}>
        <Activity size={48} color="var(--color-gym)" />
        <div>
          <h2 style={{ fontSize: '3rem', margin: 0 }}>Gym-Sync</h2>
          <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Performance & Recovery</p>
        </div>
      </div>

      {data && (
        <>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1.5rem', width: '100%', marginBottom: '3rem' }}>
             {data.zones.map((z, i) => (
                <motion.div 
                  key={z.Zone}
                  initial={{ scale: 0.9, opacity: 0 }}
                  whileInView={{ scale: 1, opacity: 1 }}
                  transition={{ delay: i * 0.1 }}
                  viewport={{ once: true }}
                  className="glass-card"
                  style={{ textAlign: 'center', borderTop: `4px solid ${z.Occupancy > 80 ? '#ff4b4b' : 'var(--color-gym)'}` }}
                >
                    <h1 style={{ fontSize: '3rem', margin: 0 }}>{z.Icon}</h1>
                    <h3 style={{ margin: '1rem 0 0.5rem 0', color: 'white' }}>{z.Zone}</h3>
                    <h2 style={{ fontSize: '2.5rem', margin: 0, color: z.Occupancy > 80 ? '#ff4b4b' : 'var(--color-gym)' }}>{z.Occupancy}%</h2>
                    <p style={{ color: 'var(--text-secondary)', margin: '0.5rem 0 0 0' }}>Wait: {z['Wait Time']} mins</p>
                </motion.div>
             ))}
          </div>

          <div style={{ display: 'flex', gap: '2rem', width: '100%', flexWrap: 'wrap' }}>
             <motion.div className="glass-card" style={{ flex: 1, minWidth: '300px' }}>
                <h3 style={{ color: 'var(--color-gym)', marginBottom: '1rem' }}>🤝 Spotter Sync</h3>
                <p style={{ color: 'var(--text-secondary)' }}>Find a workout partner currently at the Sports Complex.</p>
                
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', marginTop: '1rem' }}>
                    {data.spotters.map(s => (
                        <div key={s} style={{ background: 'rgba(122,0,255,0.1)', padding: '1rem', borderRadius: '8px', borderLeft: '3px solid var(--color-gym)' }}>
                           <p style={{ margin: 0, color: 'white' }}>🔹 <strong>{s}</strong> is available to spot.</p>
                        </div>
                    ))}
                </div>
                
                {isSpotted ? (
                    <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} style={{ background: '#4CAF50', color: 'white', padding: '0.75rem', borderRadius: '8px', textAlign: 'center', marginTop: '1.5rem', fontWeight: 'bold' }}>
                        ✅ You are now marked as a Spotter!
                    </motion.div>
                ) : (
                    <button className="btn" style={{ background: 'var(--color-gym)', color: 'white', width: '100%', marginTop: '1.5rem' }} onClick={() => setIsSpotted(true)}>🙋 Mark Me as Spotter</button>
                )}
             </motion.div>

             <motion.div className="glass-card" style={{ flex: 1, minWidth: '300px' }}>
                <h3 style={{ color: 'var(--color-gym)', marginBottom: '1rem' }}>🍗 Post-Workout Fuel</h3>
                
                <div style={{ padding: '2rem', background: 'rgba(255,255,255,0.02)', borderRadius: '12px', textAlign: 'center' }}>
                    <p style={{ color: 'var(--text-secondary)', margin: '0 0 1rem 0' }}>Today's Recovery Meal:</p>
                    <h2 style={{ fontSize: '2rem', margin: '0 0 1rem 0', color: 'white' }}>{data.recovery_meal}</h2>
                    
                    {data.is_high_protein ? (
                        <p style={{ color: '#4CAF50', fontWeight: 'bold', margin: 0 }}>🔥 High Protein detected! Perfect for muscle recovery.</p>
                    ) : (
                        <p style={{ color: '#ffb700', fontWeight: 'bold', margin: 0 }}>⚠️ Low in protein. Consider a protein shake!</p>
                    )}
                </div>
             </motion.div>
          </div>
        </>
      )}
    </div>
  );
}

export default GymApp;
