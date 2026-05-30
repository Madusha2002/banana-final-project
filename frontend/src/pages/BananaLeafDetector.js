import Detector from "../Components/Detector/Detector";

function BananaLeafDetector() {
  return (
    <Detector
      title="Banana Leaf Disease Detection"
      apiEndpoint="http://127.0.0.1:8000/banana-leaf/uploadfile/"
    />
  );
}

export default BananaLeafDetector;
