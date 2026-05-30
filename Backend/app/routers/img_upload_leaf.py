from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from PIL import Image
import io, os

from app.utils.leaf_pdf_generator import generate_leaf_report_pdf_v2
from app.services.prediction_service import predict_disease
from app.services.disease_service import get_disease_details
from app.services.ai_precaution_service import generate_ai_precautions
from app.database.db import SessionLocal
from app.models.prediction import Prediction
from app.hashing.jwt_token import get_current_user

router = APIRouter(prefix="/uploadfile", tags=["upload"])

UPLOAD_IMAGE_DIR = "app/uploads/images"
os.makedirs(UPLOAD_IMAGE_DIR, exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/leaf/")
async def upload_leaf(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Invalid image type")

    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    image_name = f"leaf_{current_user.id}_{file.filename}"
    image_path = os.path.join(UPLOAD_IMAGE_DIR, image_name)
    image.save(image_path)

    result = predict_disease(image_bytes)
    details = get_disease_details(result["disease"])
    ai_text = generate_ai_precautions(result["disease"])

    pdf_url = generate_leaf_report_pdf_v2(
        user_id=current_user.id,
        disease=result["disease"],
        confidence=float(result["confidence"]),
        details=details,
        ai_precautions=ai_text,
        image_path=image_path
        
    )

    prediction = Prediction(
        user_id=current_user.id,
        image_type="leaf",
        disease=result["disease"],
        confidence=float(result["confidence"]),
        description=details["description"],
        image_path=image_path,
        pdf_url=pdf_url 
    )

    db.add(prediction)
    db.commit()

    return {
        "disease": result["disease"],
        "confidence": round(float(result["confidence"]), 2),
        "description": details["description"],
        "natural_remedies": details["natural_remedies"],
        "chemical_treatment": details["chemical_treatment"],
        "prevention_tips": details["prevention_tips"],
        "ai_precautions": ai_text,
        "pdf_url": pdf_url
    }
