

from PIL import Image
import numpy as np
import io

from app.ml.model_loader import model
from app.ml.image_preprocessing import preprocess_image




CLASS_NAMES = [
    "Black_Sigatoka",
    "Healthy",
    "Insect",
    "Not_Banana_Leaf"
]

PATCH_SIZE = 128
STEP = 64
MAX_PATCHES = 50


INSECT_PATCH_THRESHOLD = 0.80     
MIN_INSECT_PATCHES = 2           
MAX_INSECT_PROB_OVERRIDE = 0.85  

SIGATOKA_THRESHOLD = 0.60


UNCERTAIN_THRESHOLD = 0.70
UNCERTAIN_MARGIN = 0.15


STRONG_HEALTHY_LOCK = 0.95           
MIN_FULL_INSECT_FOR_OVERRIDE = 0.20  




def analyze_patches(img: Image.Image) -> dict:
  
    img_width, img_height = img.size

   
    if img_width < PATCH_SIZE or img_height < PATCH_SIZE:
        return {
            "avg_patch_pred": None,
            "max_insect_prob": 0.0,
            "insect_patch_count": 0
        }

    insect_patch_count = 0
    max_insect_prob = 0.0
    patch_preds = []
    count = 0

    for y in range(0, img_height - PATCH_SIZE + 1, STEP):
        for x in range(0, img_width - PATCH_SIZE + 1, STEP):
            if count >= MAX_PATCHES:
                break

            patch = img.crop((x, y, x + PATCH_SIZE, y + PATCH_SIZE))
            patch = patch.resize((224, 224))

          
            patch_array = np.array(patch, dtype=np.float32)
            patch_array = np.expand_dims(patch_array, axis=0)

            pred = model.predict(patch_array, verbose=0)[0]
            patch_preds.append(pred)

            insect_prob = float(pred[2])  
            if insect_prob > max_insect_prob:
                max_insect_prob = insect_prob

            if insect_prob >= INSECT_PATCH_THRESHOLD:
                insect_patch_count += 1

            count += 1

        if count >= MAX_PATCHES:
            break

    avg_patch_pred = np.mean(patch_preds, axis=0) if patch_preds else None

    return {
        "avg_patch_pred": avg_patch_pred,
        "max_insect_prob": max_insect_prob,
        "insect_patch_count": insect_patch_count
    }




def predict_disease(image_bytes: bytes) -> dict:
   

    # Load image for patch scanning
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")

   
    img.thumbnail((1024, 1024))

   
    patch_info = analyze_patches(img)
    max_insect_prob = float(patch_info["max_insect_prob"])
    insect_patch_count = int(patch_info["insect_patch_count"])

    
    full_pred = model.predict(preprocess_image(image_bytes), verbose=0)[0]

    # Extract class confidences
    sigatoka_conf = float(full_pred[0])
    healthy_conf = float(full_pred[1])
    insect_conf_full = float(full_pred[2])
    notleaf_conf = float(full_pred[3])

   
    top1_index = int(np.argmax(full_pred))
    top2_index = int(np.argsort(full_pred)[-2])
    top1_conf = float(full_pred[top1_index])
    top2_conf = float(full_pred[top2_index])
    margin = top1_conf - top2_conf
    predicted_label = CLASS_NAMES[top1_index]

   

   
    if healthy_conf >= STRONG_HEALTHY_LOCK:
        disease = "Healthy"
        confidence = healthy_conf * 100

    
    elif predicted_label == "Not_Banana_Leaf" and notleaf_conf >= 0.70:
        disease = "Not_Banana_Leaf"
        confidence = notleaf_conf * 100

   
    elif predicted_label == "Black_Sigatoka" and sigatoka_conf >= SIGATOKA_THRESHOLD:
        disease = "Black_Sigatoka"
        confidence = sigatoka_conf * 100

  
    elif (
        ((insect_patch_count >= MIN_INSECT_PATCHES) or (max_insect_prob >= MAX_INSECT_PROB_OVERRIDE))
        and (insect_conf_full >= MIN_FULL_INSECT_FOR_OVERRIDE)
    ):
        disease = "Insect"
        confidence = max(max_insect_prob, insect_conf_full) * 100

    
    elif top1_conf < UNCERTAIN_THRESHOLD or margin < UNCERTAIN_MARGIN:
        disease = "Uncertain"
        confidence = top1_conf * 100

    
    else:
        disease = predicted_label
        confidence = top1_conf * 100

    print("Full prediction:", full_pred)
    print("Top1:", predicted_label, "Top1 conf:", top1_conf)
    print("Top2:", CLASS_NAMES[top2_index], "Top2 conf:", top2_conf, "Margin:", margin)
    print("Patch insect count:", insect_patch_count)
    print("Max patch insect prob:", max_insect_prob)
    print("Full insect conf:", insect_conf_full, "Full healthy conf:", healthy_conf)
    print("Final disease:", disease)

    return {
        "disease": disease,
        "confidence": round(float(confidence), 2)
    }