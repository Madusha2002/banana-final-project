import { useState } from "react";
import Navbar from "../Components/Navbar/Navbar";
import Footer from "../Components/Footer/Footer";
import HomePageWrapper from "../Components/PageWrapper/HomePageWrapper";
import toast, { Toaster } from "react-hot-toast"; // 1. Import toast
import "./Contact.css";

function Contact() {
  const [form, setForm] = useState({
    name: "",
    contact: "",
    email: "",
    message: ""
  });

  // Custom styling to match your Banana Project theme
  const toastStyle = {
    borderRadius: '12px',
    background: 'rgba(15, 23, 42, 0.9)', // Dark slate glass
    color: '#fff',
    border: '1px solid rgba(255, 215, 0, 0.4)', // Gold border
    backdropFilter: 'blur(10px)',
    fontFamily: 'Poppins, sans-serif'
  };

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const loadingToast = toast.loading("Sending your message...", { style: toastStyle });
    
    try {
      const res = await fetch("http://127.0.0.1:8000/contact/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(form)
      });

      const data = await res.json();
      
      // Update loading toast to success
      toast.success(data.message || "Message sent successfully!", {
        id: loadingToast,
        icon: '📨',
        style: toastStyle,
      });

      setForm({ name: "", contact: "", email: "", message: "" });
    } catch (err) {
      toast.error("Failed to send message. Please try again.", {
        id: loadingToast,
        style: toastStyle,
      });
    }
  };

  return (
    <HomePageWrapper>
      {/* 2. Add Toaster at bottom-right */}
      <Toaster position="bottom-right" reverseOrder={false} />
      
      <Navbar />
      <div className="main-dashboard-container">
        <div className="sticky-layout-grid">
          <main className="contact-main-content">
            <div className="contact-glass-card">
              <h1 className="gold-title">Contact Us</h1>
              <p className="contact-subtitle">
                Have questions about our <strong>MobileNetV2</strong> detection model? 
                Send us a message and our team will get back to you.
              </p>

              <form onSubmit={handleSubmit} className="contact-form">
                <input
                  type="text"
                  name="name"
                  placeholder="Your Name"
                  value={form.name}
                  onChange={handleChange}
                  required
                />
                <input
                  type="text"
                  name="contact"
                  placeholder="Contact Number"
                  value={form.contact}
                  onChange={handleChange}
                  required
                />
                <input
                  type="email"
                  name="email"
                  placeholder="Email Address"
                  value={form.email}
                  onChange={handleChange}
                  required
                />
                <textarea
                  name="message"
                  placeholder="Your Message"
                  value={form.message}
                  onChange={handleChange}
                  required
                />
                <button type="submit" className="contact-btn">Send Message</button>
              </form>
            </div>
          </main>
          <aside className="sidebar-column"></aside>
        </div>
      </div>
      <Footer/>
    </HomePageWrapper>
  );
}

export default Contact;