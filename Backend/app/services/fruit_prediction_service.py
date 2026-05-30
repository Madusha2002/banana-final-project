from PIL import Image
import numpy as np
import io
from app.ml.model_loader_fruit import fruit_model
from app.ml.image_preprocessing import preprocess_image

FRUIT_CLASS_NAMES = ["Anthacrose", "Healthy Banana", "Not_Banana_Fruit", "Scaring Beetle"]

def predict_fruit(image_bytes: bytes) -> dict:
    img_array = preprocess_image(image_bytes)

    preds = fruit_model.predict(img_array, verbose=0)[0]

    top1_index = int(np.argmax(preds))
    top2_index = int(np.argsort(preds)[-2])

    top1_conf = float(preds[top1_index])
    top2_conf = float(preds[top2_index])

    confidence = round(top1_conf * 100, 2)
    margin = top1_conf - top2_conf

    
    if top1_conf < 0.70 or margin < 0.15:
        return {
            "disease": "Uncertain",
            "confidence": confidence
        }

    return {
        "disease": FRUIT_CLASS_NAMES[top1_index],
        "confidence": confidence
    }