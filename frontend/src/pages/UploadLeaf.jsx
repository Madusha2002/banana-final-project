import React, { useState } from "react";

function UploadLeaf() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file) {
      alert("Please select an image");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      // ✅ THIS IS WHERE YOUR CODE GOES
      const res = await fetch(
        "http://localhost:8000/uploadfile/leaf/",
        {
          method: "POST",
          body: formData,
          credentials: "include" // IMPORTANT if JWT cookie auth
        }
      );

      const data = await res.json();

      // ✅ OPEN PDF
      window.open(
        `http://localhost:8000${data.pdf_report}`,
        "_blank"
      );

    } catch (err) {
      console.error(err);
      alert("Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2>Upload Banana Leaf</h2>

      <form onSubmit={handleSubmit}>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button type="submit" disabled={loading}>
          {loading ? "Processing..." : "Upload & Generate PDF"}
        </button>
      </form>
    </div>
  );
}

export default UploadLeaf;
