from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.models.prediction import Prediction
from app.hashing.jwt_token import get_current_user
from app.models.user import User
import os

router = APIRouter(prefix="/history", tags=["history"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.get("/")
def get_history(
    current_user: User = Depends(get_current_user),  # 🔥 FIX
    db: Session = Depends(get_db)
):
    predictions = (
        db.query(Prediction)
        .filter(Prediction.user_id == current_user.id)
        .order_by(Prediction.created_at.desc())
        .all()
    )

    return [
        {
            "id": p.id,
            "image_type": p.image_type,
            "disease": p.disease,
            "confidence": p.confidence,
            "description": p.description,
            "status": p.status,
            "image_path": p.image_path,
            "created_at": p.created_at.isoformat(),
            "pdf_url": p.pdf_url
        }
        for p in predictions
    ]



@router.delete("/{prediction_id}")
def delete_prediction(
    prediction_id: int,
    current_user: User = Depends(get_current_user),  # 🔥 FIX
    db: Session = Depends(get_db)
):
    prediction = (
        db.query(Prediction)
        .filter(
            Prediction.id == prediction_id,
            Prediction.user_id == current_user.id
        )
        .first()
    )

    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")

    if prediction.image_path and os.path.exists(prediction.image_path):
        os.remove(prediction.image_path)

    db.delete(prediction)
    db.commit()

    return {"message": "Prediction deleted successfully"}
