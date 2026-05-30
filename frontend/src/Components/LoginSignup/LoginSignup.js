import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { loginUser, registerUser } from "../../api/auth";
import toast, { Toaster } from "react-hot-toast"; 

import "./LoginSignup.css";
import user_icon from "../Assets/user.png";
import password_icon from "../Assets/password.png";
import email_icon from "../Assets/email.png";

const LoginSignup = () => {
  const [action, setAction] = useState("Login");
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const navigate = useNavigate();

 
  const toastStyle = {
    borderRadius: '12px',
    background: 'rgba(15, 23, 42, 0.9)', 
    color: '#fff',
    border: '1px solid rgba(255, 215, 0, 0.3)', 
    backdropFilter: 'blur(10px)',
  };

  const handleSubmit = async () => {
    try {
      if (!email || !password || (action === "Sign Up" && !username)) {
        toast.error("Please fill all required fields.", { style: toastStyle });
        return;
      }

      if (action === "Login") {
        const res = await loginUser({ email, password });

        localStorage.setItem("token", res.access_token);
        localStorage.setItem("user", JSON.stringify(res.user));
        
        
        toast.success(`Welcome back, ${res.user.username}!`, {
          icon: '🍌',
          style: toastStyle,
          duration: 3000,
        });

        const role = (res.user?.role || "").trim().toLowerCase();

        
            setTimeout(() => {
        if (role === "admin") {
          window.location.href = "/admin";
        } else {
          window.location.href = "/home";
        }
      }, 1000);

        return;
      }

      
      await registerUser({ username, email, password });
      toast.success("Registration successful! Please login.", { style: toastStyle });

      setUsername("");
      setPassword("");
      setAction("Login");
    } catch (err) {
      const msg = err?.response?.data?.detail || err?.message || "Invalid credentials";
      toast.error(msg, { style: toastStyle });
    }
  };

  return (
    <div className="login-page">
      
      <Toaster position="bottom-right" reverseOrder={false} />

      <div className="bg-heading">
        <h1>Banana Disease Detection</h1>
        <p>Expert AI diagnostics for your plantation health.</p>
      </div>

      <div className="container">
        <div className="header">
          <div className="text">{action}</div>
          <div className="underline"></div>
        </div>

        <div className="inputs">
          {action === "Sign Up" && (
            <div className="input">
              <img src={user_icon} alt="user" />
              <input
                placeholder="Username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
              />
            </div>
          )}

          <div className="input">
            <img src={email_icon} alt="email" />
            <input
              placeholder="Email Address"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <div className="input">
            <img src={password_icon} alt="password" />
            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>
        </div>

        <div className="submit-container">
          <div className="Submit" onClick={handleSubmit}>
            {action}
          </div>
        </div>

        <div className="switch-text">
          {action === "Login" ? (
            <p>New here? <span onClick={() => setAction("Sign Up")}>Create Account</span></p>
          ) : (
            <p>Already a member? <span onClick={() => setAction("Login")}>Login Now</span></p>
          )}
        </div>
      </div>
    </div>
  );
};

export default LoginSignup;