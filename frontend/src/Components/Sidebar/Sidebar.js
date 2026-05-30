import { NavLink } from "react-router-dom";
import { useEffect, useState } from "react";
import "./Sidebar.css";

function Sidebar() {
  const [user, setUser] = useState(null);

  useEffect(() => {
    const token = localStorage.getItem("token");

    if (!token) return;

    fetch("http://localhost:8000/users/me", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((res) => res.json())
      .then((data) => setUser(data))
      .catch((err) => console.error("User fetch error", err));
  }, []);

  return (
    <div className="sidebar">
      <h3>{user ? user.username : "Loading..."}</h3>
      <p>{user ? user.email : ""}</p>

      <NavLink to="/Home" className="side-btn">
        Home
      </NavLink>

      <NavLink to="/fruit" className="side-btn">
        Banana Fruit Disease Detection
      </NavLink>

      <NavLink to="/leaf" className="side-btn">
        Banana Leaf Disease Detection
      </NavLink>

      <NavLink to="/about" className="side-btn">
        About Us
      </NavLink>

      <NavLink to="/contact" className="side-btn">
        Contact Us
      </NavLink>

      <NavLink to="/history" className="side-btn">
        History
      </NavLink>
    </div>
  );
}

export default Sidebar;
