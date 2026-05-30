from tensorflow.keras.models import load_model
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models_ml",
    "banana_fruit_efficientnetv2b0_final.h5"
)

fruit_model = load_model(MODEL_PATH)

print("Banana fruit model loaded successfully")
