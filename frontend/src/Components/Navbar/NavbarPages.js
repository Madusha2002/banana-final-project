import { useNavigate } from "react-router-dom";
import "./NavbarPages.css";
import logo from "../Assets/banana_log.png";

function Navbar({ type }) {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    navigate("/login", { replace: true });
  };

  return (
    <nav className="navbar">
      <div className="logo">
        <img src={logo} alt="Banana Logo" className="logo-img" />
        <span>
          {/* Logic to show combined title for Admin */}
          {type === "admin" 
            ? "Banana Leaf & Fruit Disease Detection" 
            : `Banana ${type === "leaf" ? "Leaf" : "Fruit"} Disease Detection`
          }
        </span>
      </div>

      <button className="logout-btn" onClick={handleLogout}>
        Logout
      </button>
    </nav>
  );
}

export default Navbar;