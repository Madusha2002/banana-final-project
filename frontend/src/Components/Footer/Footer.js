import React from 'react';
import './Footer.css';

const Footer = () => {
  return (
    <footer className="glass-footer">
      <div className="footer-content">
        
        
        <div className="footer-section brand">
          <h2 className="gold-text">Banana Leaf & Fruit</h2>
          <p>Protecting harvests with AI-driven disease detection technology. Simple, fast, and accurate.</p>
          <div className="footer-socials">
             <i className="fab fa-facebook"></i>
             <i className="fab fa-twitter"></i>
             <i className="fab fa-instagram"></i>
          </div>
        </div>

        
        <div className="footer-section">
          <h3>Quick Links</h3>
          <ul>
            <li><a href="/about">About Us</a></li>
            <li><a href="/leaf">Start Scanning</a></li>
            <li><a href="/history">Watch History</a></li>
          
          </ul>
        </div>

        
        <div className="footer-section">
          <h3>Support</h3>
          <ul>
            <li><a href="/Contact">Help Center</a></li>
            
          </ul>
        </div>

        
        <div className="footer-section">
          <h3>Contact</h3>
          <p>Email: Madushaperera64@gmail.com</p>
          <p>Location: Colombo, Sri Lanka</p>
          <p>Phone: +94 77 008 9948</p>
        </div>

      </div>
      
      <div className="footer-bottom">
        <p>&copy; 2026 Banana Disease Detector. All Rights Reserved.</p>
      </div>
    </footer>
  );
};

export default Footer;