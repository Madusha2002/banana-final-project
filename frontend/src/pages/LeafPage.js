import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import NavbarPages from "../Components/Navbar/NavbarPages";
import Sidebar from "../Components/Sidebar/Sidebar";
import Detector from "../Components/Detector/Detector";
import Footer from "../Components/Footer/Footer";
import "./LeafandFruitPage.css"; 

function LeafPage() {
  return (
    <HomePageWrapper>
      <NavbarPages type="leaf" />
      <div className="dashboard-main-wrapper">
        <div className="glass-layout-grid">
          {/* Main Area */}
          <main className="detector-container">
            <Detector type="leaf" />
          </main>

          {/* Locked Sidebar Area */}
          <aside className="sidebar-container">
            <Sidebar />
          </aside>
        </div>
      </div>
      <Footer/>
    </HomePageWrapper>
  );
}

export default LeafPage;