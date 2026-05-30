from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from PIL import Image
import io, os

from app.database.db import SessionLocal
from app.models.prediction import Prediction
from app.models.user import User
from app.hashing.jwt_token import get_current_user
from app.services.fruit_prediction_service import predict_fruit
from app.services.disease_service_fruit import get_fruit_disease_details
from app.services.ai_precaution_service import generate_ai_precautions
from app.utils.fruit_pdf_generator import generate_fruit_report_pdf

router = APIRouter(prefix="/uploadfile", tags=["fruit-upload"])

IMAGE_DIR = "app/uploads/images"
os.makedirs(IMAGE_DIR, exist_ok=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/fruit/")
async def upload_fruit(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Invalid image format")

    image_bytes = await file.read()

    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file")

    image_name = f"fruit_{current_user.id}_{file.filename}"
    image_path = os.path.join(IMAGE_DIR, image_name)
    img.save(image_path)

    # Prediction
    result = predict_fruit(image_bytes)
    details = get_fruit_disease_details(result["disease"])

    raw_ai = generate_ai_precautions(result["disease"])
    ai_precautions = "\n".join(raw_ai) if isinstance(raw_ai, list) else str(raw_ai)

    pdf_path = generate_fruit_report_pdf(
        user_id=current_user.id,
        disease=result["disease"],
        confidence=float(result.get("confidence", 0)),
        details=details,
        ai_precautions=ai_precautions,
        image_path=image_path
        
    )

    prediction = Prediction(
        user_id=current_user.id,
        image_type="fruit",
        disease=result["disease"],
        confidence=float(result.get("confidence", 0)),
        description=details.get("description", ""),
        image_path=image_path,
        pdf_url=pdf_path,
        status="healthy" if "Healthy" in result["disease"] else "diseased"
        
    )

    db.add(prediction)
    db.commit()

    return {
        "disease": result["disease"],
        "confidence": round(float(result.get("confidence", 0)), 2),
        "description": details.get("description", ""),
        "natural_remedies": details.get("natural_remedies", []),
        "chemical_treatment": details.get("chemical_treatment", []),
        "prevention_tips": details.get("prevention_tips", []),
        "ai_precautions": ai_precautions,
        "pdf_url": f"/uploads/reports/fruit_report_user_{current_user.id}.pdf"
    }
