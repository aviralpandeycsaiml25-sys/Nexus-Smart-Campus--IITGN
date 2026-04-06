import React from 'react';
import { useScroll, useTransform } from 'framer-motion';
import HeroSection from './components/HeroSection';
import GuardianApp from './components/GuardianApp';
import ResourcesApp from './components/ResourcesApp';
import MessApp from './components/MessApp';
import WashWatchApp from './components/WashWatchApp';
import GymApp from './components/GymApp';
import './index.css';

function App() {
  const { scrollYProgress } = useScroll();
  const backgroundY = useTransform(scrollYProgress, [0, 1], ['0%', '50%']);

  return (
    <div className="app-container">
      <HeroSection backgroundY={backgroundY} />
      
      <main>
        <section id="guardian">
          <GuardianApp />
        </section>
        
        <section id="resources">
          <ResourcesApp />
        </section>
        
        <section id="mess">
          <MessApp />
        </section>
        
        <section id="washwatch">
          <WashWatchApp />
        </section>
        
        <section id="gym">
          <GymApp />
        </section>
      </main>

      <footer style={{ padding: '2rem', textAlign: 'center', color: 'var(--text-secondary)', borderTop: '1px solid rgba(255,255,255,0.1)' }}>
          <p>© 2026 Smart Campus Nexus • IIT Gandhinagar</p>
      </footer>
    </div>
  );
}

export default App;
