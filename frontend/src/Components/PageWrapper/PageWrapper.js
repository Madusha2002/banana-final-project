
import bgImage from "../Assets/pages_Bg_Img.png";

export default function PageWrapper({ children }) {
  return (
    <div
      style={{
        backgroundImage: `url(${bgImage})`,
        backgroundSize: "cover",
        backgroundPosition: "center",
        backgroundRepeat: "no-repeat",
        minHeight: "100vh",
      }}
    >
      {children}
    </div>
  );
}
