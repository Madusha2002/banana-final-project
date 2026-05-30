
from tensorflow.keras.models import load_model
import os

MODEL_PATH = os.path.join(
            os.path.dirname(__file__),
            "..",
            "models_ml",
            "banana_leaf_model_final_v4.h5"
)

model =load_model(MODEL_PATH)

print("Banana leaf model loaded successfully")
