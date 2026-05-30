
import bgImage from "../Assets/Homepage.jpg";

export default function HomePageWrapper({ children }) {
  return (
    <div
      style={{
        position: "relative",
        minHeight: "100vh",
        width: "100%", 
        backgroundImage: `url(${bgImage})`,
        backgroundSize: "cover",
        backgroundPosition: "center",
        backgroundRepeat: "no-repeat",
        backgroundAttachment: "fixed",
      }}
    >
      
      <div
        style={{
          position: "fixed", 
          inset: 0, 
          backgroundColor: "rgba(0, 0, 0, 0.5)",
          zIndex: 0,
          pointerEvents: "none", 
        }}
      ></div>

      
      <div style={{ position: "relative", zIndex: 1, width: "100%" }}>
        {children}
      </div>
    </div>
  );
}