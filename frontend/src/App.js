import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import LoginPage from "./pages/LoginPage";
import HomePage from "./pages/HomePage";
import LeafPage from "./pages/LeafPage";
import FruitPage from "./pages/FruitPage";
import HistoryPage from "./pages/HistoryPage";
import AboutPage from "./pages/Aboutpage";
import Contact from "./pages/Contact";
import AdminPage from "./pages/AdminPage";

function App() {
  // Retrieve user data from localStorage
  const user = JSON.parse(localStorage.getItem("user"));
  
  //  Check for the 'admin' role instead of a specific email
  const isAdmin = user?.role?.toLowerCase() === "admin";

  return (
    <Router>
      <Routes>
        <Route path="/" element={<Navigate to="/login" />} />
        <Route path="/login" element={<LoginPage />} />

        {/* This route now correctly uses the database role */}
        <Route
          path="/admin"
          element={isAdmin ? <AdminPage /> : <Navigate to="/home" />}
        />

        <Route path="/home" element={<HomePage />} />
        <Route path="/leaf" element={<LeafPage />} />
        <Route path="/fruit" element={<FruitPage />} />
        <Route path="/history" element={<HistoryPage />} />
        <Route path="/about" element={<AboutPage />} />
        <Route path="/contact" element={<Contact />} />

        {/* Catch-all redirect */}
        <Route path="*" element={<Navigate to="/home" />} />
      </Routes>
    </Router>
  );
}

export default App;