import React, { useEffect, useState, useCallback } from "react";
import { useNavigate } from "react-router-dom";
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer } from "recharts";
import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import Navbar from "../Components/Navbar/Navbar";
import Footer from "../Components/Footer/Footer";
import "./HomePage.css";

function HomePage() {
  const navigate = useNavigate();

  const [data, setData] = useState({
    stats: {
      leaf: { total: 0, healthy: 0, diseased: 0 },
      fruit: { total: 0, healthy: 0, diseased: 0 }
    },
    today_uploads: 0,
    recent_uploads: []
  });

  const fetchDashboard = useCallback(async () => {
    try {
      const token = localStorage.getItem("token");
      if (!token) return;

      const res = await fetch("http://localhost:8000/dashboard/home", {
        headers: { Authorization: `Bearer ${token}` }
      });

      if (res.ok) {
        const json = await res.json();
        setData(json);
      }
    } catch (err) {
      console.error("Dashboard fetch error:", err);
    }
  }, []);

  useEffect(() => {
    fetchDashboard();
    const interval = setInterval(fetchDashboard, 5000);
    return () => clearInterval(interval);
  }, [fetchDashboard]);

  const leafData = [
    { name: "Healthy", value: data.stats?.leaf?.healthy || 0 },
    { name: "Diseased", value: data.stats?.leaf?.diseased || 0 },
  ];

  const fruitData = [
    { name: "Healthy", value: data.stats?.fruit?.healthy || 0 },
    { name: "Diseased", value: data.stats?.fruit?.diseased || 0 },
  ];

  return (
    <HomePageWrapper>
      <Navbar />
      <div className="homepage-overlay">
        <div className="content-limit">
          
          <header className="hero-section">
            <h1 className="hero-title">Banana Disease Detector <span className="leaf-emoji">🌿</span></h1>
            <p className="hero-subtitle">Utilizing Artificial Intelligence to protect your harvest and improve yield.</p>
            <div className="hero-buttons">
              <button className="btn-gold" onClick={() => navigate("/leaf")}>Scan Leaf</button>
              <button className="btn-outline" onClick={() => navigate("/fruit")}>Scan Fruit</button>
            </div>
          </header>

          {/* Stats Section */}
          <div className="stats-grid">
            <div className="mini-glass-card">
              <h3 className="card-label">Leaf Health Analysis</h3>
              <div className="chart-wrapper">
                <ResponsiveContainer width="100%" height={200}>
                  <PieChart>
                    <Pie data={leafData} innerRadius={60} outerRadius={80} paddingAngle={5} dataKey="value">
                      <Cell fill="#22c55e" /><Cell fill="#ef4444" />
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
                <div className="chart-center-text">
                  <span className="percentage">
                    {data.stats.leaf.total > 0 ? Math.round((data.stats.leaf.healthy / data.stats.leaf.total) * 100) : 0}%
                  </span>
                  <span className="label">Healthy</span>
                </div>
              </div>
            </div>

            <div className="mini-glass-card">
              <h3 className="card-label">Fruit Health Analysis</h3>
              <div className="chart-wrapper">
                <ResponsiveContainer width="100%" height={200}>
                  <PieChart>
                    <Pie data={fruitData} innerRadius={60} outerRadius={80} paddingAngle={5} dataKey="value">
                      <Cell fill="#22c55e" /><Cell fill="#ef4444" />
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
                <div className="chart-center-text">
                  <span className="percentage">
                    {data.stats.fruit.total > 0 ? Math.round((data.stats.fruit.healthy / data.stats.fruit.total) * 100) : 0}%
                  </span>
                  <span className="label">Healthy</span>
                </div>
              </div>
            </div>

            <div className="mini-glass-card daily-summary">
              <h3 className="card-label">Daily Overview</h3>
              <div className="summary-content">
                <div className="big-number-display">
                  <span className="count">{data.today_uploads}</span>
                  <p>New Uploads Today</p>
                </div>
                <button className="btn-view-history" onClick={() => navigate("/history")}>View History</button>
              </div>
            </div>
          </div>

          {/* Recent History - Fixed Logic */}
          <div className="recent-detections-container">
            <h3 className="section-title">Recent History</h3>
            <div className="recent-scroll-row">
              {data.recent_uploads?.length > 0 ? (
                data.recent_uploads.map((p, idx) => (
                  <div className="detection-card" key={idx}>
                    <div className="detection-image-box">
                      <img 
                        src={`http://localhost:8000/${p.image_path.replace('app/', '')}`} 
                        alt="upload" 
                      />
                      <div className="confidence-badge">
                        {p.confidence > 100 ? (p.confidence / 100).toFixed(2) : p.confidence}% Match
                      </div>
                    </div>
                    <div className="detection-info">
                      <h4>{p.disease.replace(/_/g, ' ')}</h4>
                      <p>{p.image_type} • {new Date(p.uploaded_at).toLocaleDateString()}</p>
                    </div>
                  </div>
                ))
              ) : (
                <p className="description-text">No recent uploads found.</p>
              )}
            </div>
          </div>

          {/* Disease Identification Guide */}
          <div className="glass-card-full disease-explorer">
              <h2 className="gold-title-center">Disease Identification Guide</h2>
              
              {/* 1. Leaf Disease */}
              <div className="disease-info-card">
                <div className="disease-visuals">
                  <img src="/images/black-sigatoka1.webp" alt="Sig1" className="main-feat-img" />
                  <div className="thumb-row">
                    <img src="/images/BlackSigatoka2.jpg" alt="Sig2" />
                    <img src="/images/BlackSigatoka3.jpg" alt="Sig3" />
                  </div>
                </div>
                <div className="disease-details">
                  <span className="category-tag">Leaf Disease</span>
                  <h3 className="gold-sub-text">Black Sigatoka</h3>
                  <p className="description-text">
                    Fungal streaks parallel to veins reduce the plant's photosynthetic capacity, leading to lower yields.
                  </p>
                  <ul className="symptom-list">
                    <li>Dark streaks parallel to veins.</li>
                    <li>Premature leaf death.</li>
                  </ul>
                </div>
              </div>

              <div className="divider-line" />

              {/* 2. Fruit Disease */}
              <div className="disease-info-card flipped">
                <div className="disease-details">
                  <span className="category-tag">Fruit Disease</span>
                  <h3 className="gold-sub-text">Anthracnose</h3>
                  <p className="description-text">
                    Sunken spots on peel lead to rot, often thriving in high humidity and making fruit unmarketable.
                  </p>
                  <ul className="symptom-list">
                    <li>Circular black lesions on peel.</li>
                    <li>Softening of fruit tissue.</li>
                  </ul>
                </div>
                <div className="disease-visuals">
                  <img src="/images/bananaAnthacrose1.jpeg" alt="Ant1" className="main-feat-img" />
                  <div className="thumb-row">
                    <img src="/images/bananaAnthacrose2.jpeg" alt="Ant2" />
                    <img src="/images/bananaAnthacrose3.jpg" alt="Ant3" />
                  </div>
                </div>
              </div>

              <div className="divider-line" />
               {/* 1. fruit Disease */}
              <div className="disease-info-card">
                <div className="disease-visuals">
                  <img src="/images/beetle_damage1.jpg" alt="Sig1" className="main-feat-img" />
                  <div className="thumb-row">
                    <img src="/images/beetle_damage2.jpg" alt="Sig2" />
                    <img src="/images/beetle_damage3.jpg" alt="Sig3" />
                  </div>
                </div>
                <div className="disease-details">
                  <span className="category-tag">Fruit Disease</span>
                  <h3 className="gold-sub-text">Beetle Damage</h3>
                  <p className="description-text">
                    Beetle damage on banana fruits causes dark spots and can reduce fruit quality and marketability.
                  </p>
                  <ul className="symptom-list">
                    <li>It causes brown or black rough scars or corky patches on the fruit peel.</li>
                    
                  </ul>
                </div>
              </div>

              <div className="divider-line" />

              {/* 3. Pest Damage Section - ADDED HERE */}
              <div className="disease-info-card">
                <div className="disease-visuals">
                  <img src="/images/insectDamage1.jpeg" alt="Ins1" className="main-feat-img" />
                  <div className="thumb-row">
                    <img src="/images/insectDamage2.jpeg" alt="Ins2" />
                    <img src="/images/insectDamage3.jpeg" alt="Ins3" />
                  </div>
                </div>
                <div className="disease-details">
                  <span className="category-tag">Pest Damage</span>
                  <h3 className="gold-sub-text">Insect & Thrip Damage</h3>
                  <p className="description-text">
                    Insects like Thrips feed on tissue, leaving silver scars or curling leaves, which weakens the plant.
                  </p>
                  <ul className="symptom-list">
                    <li>Silvery scarring on fruit skins.</li>
                    <li>Curling or yellowing of young leaves.</li>
                  </ul>
                </div>
              </div>
              
            </div>
        </div>
      </div>
      <Footer />
    </HomePageWrapper>
  );
}

export default HomePage;