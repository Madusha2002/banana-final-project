import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import Navbar from "../Components/Navbar/Navbar";
import Footer  from "../Components/Footer/Footer";
import "./AboutPage.css"; 

function AboutPage() {
  return (
    <HomePageWrapper>
      <Navbar />
      <div className="main-dashboard-container">
        <div className="sticky-layout-grid">
          
          <main className="about-main-content">
            <div className="about-glass-card hero-section">
              <h1 className="gold-title">About US</h1>
              <p className="about-description">
                Our platform utilizes <strong>EfficientNetV2B0</strong>, EfficientNetV2-B0 is a lightweight and efficient deep learning model used for image classification. It extracts important features from images using convolutional layers and predicts 
                the correct class with high accuracy. It is designed to train faster and use less memory while still giving good performance, making it suitable for tasks like plant disease detection and object recognition
              </p>
            </div>

            <div className="about-stats-grid">
              <div className="stat-card">
                <h2>MobileNetV2</h2>
                <p>Architecture Used</p>
              </div>
              <div className="stat-card">
                <h2>93% / 98%</h2>
                <p>AI Prediction Accuracy</p>
              </div>
              <div className="stat-card">
                <h2>Real-Time</h2>
                <p>Instant Field Analysis</p>
              </div>
            </div>
          </main>

          <aside className="sidebar-column">
            
          </aside>
          
        </div>
      </div>
      <Footer/>
    </HomePageWrapper>
  );
}

export default AboutPage;