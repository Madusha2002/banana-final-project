import React, { useEffect, useState } from "react";
import Navbar from "../Components/Navbar/Navbar";
import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import Footer from "../Components/Footer/Footer";
import "./HistoryPage.css";

function HistoryPage() {
  const [history, setHistory] = useState([]);
  const [filterType, setFilterType] = useState("all");
  const [filterDate, setFilterDate] = useState("");
  
  // State to control visible results (Starts at 5)
  const [visibleCount, setVisibleCount] = useState(5);

  useEffect(() => {
    fetch("http://localhost:8000/history/", {
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
    })
      .then(res => res.json())
      .then(data => setHistory(data))
      .catch(err => console.error(err));
  }, []);

  // Filter Logic
  const filteredHistory = history.filter(item => {
    const matchesType = filterType === "all" || item.image_type.toLowerCase() === filterType;
    const matchesDate = !filterDate || item.created_at.startsWith(filterDate);
    return matchesType && matchesDate;
  });

  // Load 5 more items per click
  const handleShowMore = () => {
    setVisibleCount(prevCount => prevCount + 5);
  };

 const downloadPDF = (url) => {
   if (!url) {
      alert("PDF not available for this record.");
      return;
   }

   window.open(`http://127.0.0.1:8000${url}`, "_blank");
};

  const deletePrediction = async (id) => {
    if (!window.confirm("Delete this record permanently?")) return;
    await fetch(`http://localhost:8000/history/${id}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
    });
    setHistory(history.filter(item => item.id !== id));
  };

  return (
    <HomePageWrapper>
      <Navbar />
      <div className="main-dashboard-container">
        <div className="sticky-layout-grid">
          
          <main className="history-main-content">
            <div className="history-glass-header">
              <h1 className="gold-title">Prediction History</h1>
              
              <div className="filter-bar">
                <div className="filter-group">
                  <label>Type:</label>
                  <select 
                    value={filterType} 
                    onChange={(e) => {setFilterType(e.target.value); setVisibleCount(5);}}
                  >
                    <option value="all">Both (Leaf & Fruit)</option>
                    <option value="leaf">Leaf Only</option>
                    <option value="fruit">Fruit Only</option>
                  </select>
                </div>

                <div className="filter-group">
                  <label>Date:</label>
                  <input 
                    type="date" 
                    value={filterDate} 
                    onChange={(e) => {setFilterDate(e.target.value); setVisibleCount(5);}} 
                  />
                </div>
              </div>
            </div>

            {filteredHistory.length === 0 ? (
              <div className="empty-history-card">
                <p>No records found matching your filters.</p>
              </div>
            ) : (
              <>
                <div className="history-grid">
                  {/* Slicing the array based on visibleCount */}
                  {filteredHistory.slice(0, visibleCount).map(item => (
                    <div className="history-card glass-card" key={item.id}>
                      <div className="card-header">
                        <span className={`type-badge ${item.image_type.toLowerCase()}`}>
                          {item.image_type}
                        </span>
                        <span className="date-text">
                          {new Date(item.created_at).toLocaleDateString('en-US', {
                            month: 'short',
                            day: 'numeric',
                            year: 'numeric'
                          })}
                        </span>
                      </div>
                      
                      <div className="card-body">
                        <p><b>Disease:</b> <span className="disease-highlight">{item.disease}</span></p>
                        <p><b>Confidence:</b> {item.confidence}%</p>
                      </div>

                      <div className="history-actions">
                        <button className="download-btn" onClick={() => downloadPDF(item.pdf_url)}>PDF</button>
                        <button className="delete-btn" onClick={() => deletePrediction(item.id)}>Delete</button>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Show More Button logic */}
                {visibleCount < filteredHistory.length && (
                  <div className="show-more-container">
                    <button className="show-more-btn" onClick={handleShowMore}>
                      Show More Results ({filteredHistory.length - visibleCount} left)
                    </button>
                  </div>
                )}
              </>
            )}
          </main>

          <aside className="sidebar-column">
        
          </aside>
        </div>
      </div>
      <Footer />
    </HomePageWrapper>
  );
}

export default HistoryPage;