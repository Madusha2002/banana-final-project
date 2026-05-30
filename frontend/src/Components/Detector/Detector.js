import { useState } from "react";
import "./Detector.css";
import { detectorConfig } from "../../Config/detectorConfig";

function Detector({ type }) {
  const config = detectorConfig[type];

  const [preview, setPreview] = useState(null);
  const [fileName, setFileName] = useState("");
  const [activeTab, setActiveTab] = useState("about");
  const [loading, setLoading] = useState(false);

  const [prediction, setPrediction] = useState({
    disease: "",
    confidence: 0,
    description: "",
    natural_remedies: [],
    chemical_treatment: [],
    prevention_tips: [],
    ai_precautions: "",
    pdf_url: ""
  });

 
  const handleFileChange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setPreview(URL.createObjectURL(file));
    setFileName(file.name);
    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    const token = localStorage.getItem("token");

    try {
      const res = await fetch(
        `${process.env.REACT_APP_API_URL}/${config.endpoint}`,
        {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`
          },
          body: formData
        }
      );

      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail || "Upload failed");
      }

      const data = await res.json();

      setPrediction({
        disease: data.disease,
        confidence: data.confidence,
        description: data.description,
        natural_remedies: data.natural_remedies || [],
        chemical_treatment: data.chemical_treatment || [],
        prevention_tips: data.prevention_tips || [],
        ai_precautions: data.ai_precautions || "",
         pdf_url: data.pdf_url || ""

      });

      setActiveTab("about");
    } catch (err) {
      console.error(err);
      alert(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="detector-wrapper">
      <div className="detector-card">

       
        <div
          className="detector-header"
          style={{ backgroundImage: `url(${config.headerImage})` }}
        >
          <h1>{config.title}</h1>
        </div>

        
        <h3 className="section-title">
          Upload Banana {type === "leaf" ? "Leaf" : "Fruit"}
        </h3>

        <input
          type="file"
          id="file-input"
          accept="image/*"
          hidden
          onChange={handleFileChange}
        />

        <button
          className="upload-btn"
          onClick={() => document.getElementById("file-input").click()}
        >
          Upload Image
        </button>

        {fileName && <p className="selected-file">{fileName}</p>}

        
        <div className="preview-box">
          {preview ? <img src={preview} alt="preview" /> : <p>No image</p>}
        </div>

        
        {loading && <p>🔄 Processing...</p>}

        
        {!loading && prediction.disease && (
          <>
            <div style={{ textAlign: "center" }}>
            <span className="disease-badge">
              {prediction.disease}
            </span>
          </div>

            {prediction.confidence > 0 && (
  <p className="confidence">
    Confidence: <strong>{prediction.confidence}%</strong>
  </p>
)}


            <div className="pdf-slot">
            {prediction.pdf_url && (
              <a
                href={`${process.env.REACT_APP_API_URL}${prediction.pdf_url}`}
                target="_blank"
                rel="noopener noreferrer"
                className="download-pdf-btn"
              >
                📄 Download Full Report (PDF)
              </a>
            )}
          </div>

          </>
        )}

        
        {!loading && prediction.disease && (
          <div className="tabs">
            {["about", "natural", "chemical", "prevention", "ai"].map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                  className={`tab ${activeTab === tab ? "active" : ""}`}
              >
                {tab.toUpperCase()}
              </button>
            ))}
          </div>
        )}

       
        {!loading && prediction.disease && (
          <div className="tab-content">
            {activeTab === "about" && <p>{prediction.description}</p>}

            {activeTab === "natural" && (
              <ul>
                {prediction.natural_remedies.length ? (
                  prediction.natural_remedies.map((i, k) => (
                    <li key={k}>{i}</li>
                  ))
                ) : (
                  <p>No natural remedies available.</p>
                )}
              </ul>
            )}

            {activeTab === "chemical" && (
              <ul>
                {prediction.chemical_treatment.length ? (
                  prediction.chemical_treatment.map((i, k) => (
                    <li key={k}>{i}</li>
                  ))
                ) : (
                  <p>No chemical treatment required.</p>
                )}
              </ul>
            )}

            {activeTab === "prevention" && (
              <ul>
                {prediction.prevention_tips.length ? (
                  prediction.prevention_tips.map((i, k) => (
                    <li key={k}>{i}</li>
                  ))
                ) : (
                  <p>No prevention tips available.</p>
                )}
              </ul>
            )}

            {activeTab === "ai" && (
              <pre style={{ whiteSpace: "pre-wrap" }}>
                {prediction.ai_precautions ||
                  "No AI precautions available."}
              </pre>
            )}
          </div>
        )}

      </div>
    </div>
  );
}

export default Detector;
