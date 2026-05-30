import { useState } from "react";
import { useNavigate } from "react-router-dom";
import "./Navbar.css";
import logo from "../Assets/banana_log.png";

function Navbar() {
  const navigate = useNavigate();
  const [activeLink, setActiveLink] = useState("Home");

  const links = [
    { name: "Home", path: "/Home" },
    { name: "Banana Leaf", path: "/leaf" },
    { name: "Banana Fruit", path: "/fruit" },
    { name: "Contact Us", path: "/contact" },
  ];

  const handleNavigation = (link) => {
    setActiveLink(link.name);
    navigate(link.path);
  };

  return (
    <nav className="glass-navbar">
      <div className="navbar-container">
        
        
        <div className="nav-logo" onClick={() => handleNavigation(links[0])}>
          <img src={logo} alt="Banana Logo" className="logo-img" />
          <span className="logo-text">Banana Disease Detection</span>
        </div>

        
        <ul className="nav-links">
          {links.map((link) => (
            <li
              key={link.name}
              className={activeLink === link.name ? "active-link" : ""}
              onClick={() => handleNavigation(link)}
            >
              {link.name}
            </li>
          ))}
        </ul>

        
        <div className="nav-actions">
          <button
            className="logout-glass-btn"
            onClick={() => navigate("/login")}
          >
            Logout
          </button>
        </div>
        
      </div>
    </nav>
  );
}

export default Navbar;