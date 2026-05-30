const API_URL = "http://127.0.0.1:8000";

export const uploadLeaf = async (file, crop) => {
  const token = localStorage.getItem("token");
  const formData = new FormData();

  formData.append("file", file);
  formData.append("crop", JSON.stringify(crop));

  const res = await fetch(`${API_URL}/uploadfile/leaf/`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: formData,
  });

  if (!res.ok) throw new Error("Upload failed");
  return res.json();
};

export const uploadFruit = async (file, crop) => {
  const token = localStorage.getItem("token");
  const formData = new FormData();

  formData.append("file", file);
  formData.append("crop", JSON.stringify(crop));

  const res = await fetch(`${API_URL}/uploadfile/fruit/`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: formData,
  });

  if (!res.ok) throw new Error("Upload failed");
  return res.json();
};
