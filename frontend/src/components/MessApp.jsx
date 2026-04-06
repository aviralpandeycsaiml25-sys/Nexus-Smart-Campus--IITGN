import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Utensils } from 'lucide-react';
import axios from 'axios';

function MessApp() {
  const [day, setDay] = useState("Monday");
  const [mealType, setMealType] = useState("Lunch");
  const [data, setData] = useState(null);

  useEffect(() => {
    axios.get(`http://localhost:8000/api/mess/${day}/${mealType}`)
      .then(res => setData(res.data))
      .catch(err => console.log(err));
  }, [day, mealType]);

  return (
    <div className="section-container" style={{ padding: '4rem 10%', background: 'linear-gradient(rgba(10,10,10,0.85), rgba(10,10,10,0.85)), url("https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=1920&q=80")', backgroundSize: 'cover', backgroundAttachment: 'fixed', backgroundPosition: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', width: '100%', marginBottom: '2rem' }}>
        <Utensils size={48} color="var(--color-mess)" />
        <div>
          <h2 style={{ fontSize: '3rem', margin: 0 }}>Smart Mess</h2>
          <p style={{ color: 'var(--text-secondary)', margin: 0 }}>Waste Management & RSVPs</p>
        </div>
      </div>

      <div style={{ display: 'flex', gap: '2rem', width: '100%', flexWrap: 'wrap' }}>
        <motion.div className="glass-card" style={{ flex: 1, minWidth: '300px', borderLeft: '4px solid var(--color-mess)' }}>
           <div style={{ display: 'flex', gap: '1rem', marginBottom: '2rem' }}>
             <select className="btn" style={{ flex: 1, background: 'rgba(0,0,0,0.5)' }} value={day} onChange={e => setDay(e.target.value)}>
                {["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"].map(d => <option key={d} value={d}>{d}</option>)}
             </select>
             <select className="btn" style={{ flex: 1, background: 'rgba(0,0,0,0.5)' }} value={mealType} onChange={e => setMealType(e.target.value)}>
                <option value="Lunch">Lunch</option>
                <option value="Dinner">Dinner</option>
             </select>
           </div>

           {data && (
             <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
               <h3 style={{ fontSize: '2rem', color: 'var(--text-primary)', marginBottom: '0.5rem' }}>🍱 {data.meal}</h3>
               <p style={{ color: 'var(--text-secondary)' }}>Student Appeal: <span style={{ color: 'var(--color-mess)', fontWeight: 'bold' }}>{data.appeal}/10</span></p>
               
               <div style={{ marginTop: '2rem', padding: '1.5rem', background: 'rgba(255,115,0,0.1)', borderRadius: '16px' }}>
                 <p style={{ margin: '0 0 1rem 0', fontWeight: 'bold' }}>♻️ Anti-Waste RSVP</p>
                 {data.rsvp_open ? (
                    <button className="btn" style={{ background: 'var(--color-mess)', color: 'white', width: '100%' }}>RSVP Now</button>
                 ) : (
                    <p style={{ color: '#ff4b4b', margin: 0 }}>⏳ RSVP Closed. Preparations started.</p>
                 )}
               </div>
             </motion.div>
           )}
        </motion.div>

        <motion.div className="glass-card" style={{ flex: 1, minWidth: '300px', display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
            <h3 style={{ color: 'var(--text-secondary)' }}>👨‍🍳 Mess Manager Insights</h3>
            {data && (
                <div style={{ marginTop: '2rem' }}>
                    <p style={{ color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>AI-Optimized Portion Count</p>
                    <h1 style={{ fontSize: '4rem', color: '#4CAF50', margin: 0 }}>{data.optimized_prep} <span style={{ fontSize: '1rem', color: 'var(--text-secondary)' }}>Plates</span></h1>
                    <p style={{ fontSize: '0.9rem', color: '#888', marginTop: '1rem' }}>
                        💡 Ghost Factor logic: Analyzing historical turnout vs. meal appeal to prevent overproduction.
                    </p>
                </div>
            )}
        </motion.div>
      </div>
    </div>
  );
}

export default MessApp;
