import React from 'react';
import { motion, useScroll, useTransform } from 'framer-motion';

function HeroSection({ backgroundY }) {
  // Using high quality wikimedia commons image
  const bgImage = "https://upload.wikimedia.org/wikipedia/commons/3/30/Academic_Area%2C_Indian_Institute_of_Technology_Gandhinagar.jpg";

  return (
    <motion.div
      className="section-container"
      style={{
        position: 'relative',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '2rem'
      }}
    >
      <motion.img
        src={bgImage}
        alt="IIT Gandhinagar Background"
        className="background-image"
        style={{ y: backgroundY }}
      />
      <div className="overlay" style={{ background: 'linear-gradient(180deg, rgba(10,10,10,0.1) 0%, rgba(10,10,10,1) 100%)' }}></div>

      <motion.div
        initial={{ opacity: 0, y: 50 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1.5, ease: "easeOut" }}
        style={{ textAlign: 'center', zIndex: 10, y: useTransform(useScroll().scrollYProgress, [0, 1], ['0%', '-50%']) }}
      >
        <img
          src="https://safety.iitgn.ac.in/ics2017/images/logo.png"
          alt="IITGN Logo"
          style={{ width: '150px', height: 'auto', marginBottom: '2rem', filter: 'drop-shadow(0px 0px 20px rgba(255,255,255,0.5))' }}
        />
        <h1 className="title-glow" style={{ fontSize: '5vw', fontWeight: 800, margin: 0, letterSpacing: '-0.03em' }}>
          Smart Campus Nexus
        </h1>
        <p
          style={{
            fontSize: '1.5rem',
            color: 'var(--text-secondary)',
            marginTop: '1rem',
            maxWidth: '600px',
            marginLeft: 'auto',  // Centers the 600px container
            marginRight: 'auto', // Centers the 600px container
            textAlign: 'center'  // Centers the lines of text inside
          }}
        >
          Experience the future of Indian Institute of Technology Gandhinagar with our next-generation digital ecosystem.
        </p>

        <motion.div
          animate={{ y: [0, 10, 0] }}
          transition={{ repeat: Infinity, duration: 2 }}
          style={{ marginTop: '4rem', color: 'var(--text-secondary)' }}
        >
          <p>Scroll to Explore</p>
          <div style={{ width: '2px', height: '50px', background: 'var(--text-secondary)', margin: '1rem auto' }}></div>
        </motion.div>
      </motion.div>
    </motion.div>
  );
}

export default HeroSection;
