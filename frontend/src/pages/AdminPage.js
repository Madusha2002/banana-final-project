import React, { useEffect, useState } from "react";
import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import NavbarPages from "../Components/Navbar/NavbarPages"; // Ensure this is the updated version

import AdminUsers from "./AdminUsers";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from "recharts";
import "./AdminPage.css";

function AdminPage() {
  const [data, setData] = useState(null);
  const [activeTab, setActiveTab] = useState("overview");

  useEffect(() => {
    const fetchStats = async () => {
      const token = localStorage.getItem("token");
      const res = await fetch("http://localhost:8000/admin/stats", {
        headers: { Authorization: `Bearer ${token}` }
      });
      if (res.ok) setData(await res.json());
    };
    fetchStats();
  }, []);

  if (!data) return <div className="loader">Initializing Command Center...</div>;

  const chartData = [
    { name: "Leaf Healthy", count: data.leaf.total - data.leaf.diseased, color: "#22c55e" },
    { name: "Leaf Diseased", count: data.leaf.diseased, color: "#ef4444" },
    { name: "Fruit Healthy", count: data.fruit.total - data.fruit.diseased, color: "#eab308" },
    { name: "Fruit Diseased", count: data.fruit.diseased, color: "#f97316" }
  ];

  return (
    <HomePageWrapper>
      {/* 1. Pass the "admin" type to show the combined project title */}
      <NavbarPages type="admin" />

      <div className="admin-dashboard-wrapper">
        <div className="admin-glass-layout">
          
          {/* LEFT SIDEBAR NAVIGATION */}
          <aside className="admin-internal-sidebar">
            <h2 className="admin-logo">Admin<span>Portal</span></h2>
            <button className={activeTab === "overview" ? "active" : ""} onClick={() => setActiveTab("overview")}>
              <i className="fas fa-chart-pie"></i> Overview
            </button>
            <button className={activeTab === "users" ? "active" : ""} onClick={() => setActiveTab("users")}>
              <i className="fas fa-users"></i> User Management
            </button>
          </aside>

          {/* MAIN CONTENT AREA */}
          <main className="admin-main-scroll">
            {activeTab === "overview" ? (
              <div className="admin-view-fade-in">
                <header className="view-header">
                  <h1>System Overview</h1>
                  <p>Real-time banana health diagnostics monitoring.</p>
                </header>

                <div className="admin-stats-grid">
                  <StatCard title="Total Users" value={data.users} icon="fa-user-friends" color="gold" />
                  <StatCard title="Total Scans" value={data.predictions} icon="fa-camera-retro" color="green" />
                  
                </div>

                <div className="admin-visual-row">
                  <div className="glass-chart-container">
                    <h3>Disease Prevalence</h3>
                    <ResponsiveContainer width="100%" height={280}>
                      <BarChart data={chartData}>
                        <XAxis dataKey="name" stroke="#94a3b8" fontSize={10} />
                        <YAxis stroke="#94a3b8" />
                        <Tooltip 
                          cursor={{fill: 'transparent'}} 
                          contentStyle={{backgroundColor: '#1e293b', border: 'none', borderRadius: '8px'}} 
                        />
                        <Bar dataKey="count" radius={[6, 6, 0, 0]}>
                          {chartData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.color} />
                          ))}
                        </Bar>
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              </div>
            ) : (
              <AdminUsers />
            )}
          </main>
        </div>
      </div>
    </HomePageWrapper>
  );
}

const StatCard = ({ title, value, icon, color }) => (
  <div className={`modern-stat-card ${color}`}>
    <div className="stat-info">
      <label>{title}</label>
      <h3>{value}</h3>
    </div>
    <div className="stat-icon-wrapper">
      <i className={`fas ${icon}`}></i>
    </div>
  </div>
);

export default AdminPage;