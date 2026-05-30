from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date, datetime, time

from app.database.db import get_db
from app.models.prediction import Prediction
from app.models.user import User
from app.hashing.jwt_token import get_current_user

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/home")
def dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = current_user

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user_id = user.id
    today_start = datetime.combine(date.today(), time.min)

    
    leaf_total = db.query(Prediction).filter(
        Prediction.image_type == "leaf",
        Prediction.user_id == user_id
    ).count()

    leaf_healthy = db.query(Prediction).filter(
        Prediction.image_type == "leaf",
        Prediction.user_id == user_id,
        Prediction.disease.like("Healthy%")
    ).count()

    leaf_diseased = leaf_total - leaf_healthy

    
    fruit_total = db.query(Prediction).filter(
        Prediction.image_type == "fruit",
        Prediction.user_id == user_id
    ).count()

    fruit_healthy = db.query(Prediction).filter(
        Prediction.image_type == "fruit",
        Prediction.user_id == user_id,
        Prediction.disease.like("Healthy%")
    ).count()

    fruit_diseased = fruit_total - fruit_healthy

    
    recent_uploads = (
        db.query(Prediction)
        .filter(Prediction.user_id == user_id)
        .order_by(Prediction.created_at.desc())
        .limit(5)
        .all()
    )

    
    today_uploads = db.query(Prediction).filter(
        Prediction.user_id == user_id,
        Prediction.created_at >= today_start
    ).count()

    recent_results = []
    for p in recent_uploads:
        recent_results.append({
            "image_type": p.image_type,
            "disease": p.disease,
            "confidence": round(p.confidence * 100, 2),
            "image_path": p.image_path,
            "uploaded_at": p.created_at.isoformat()
        })

    return {
        "stats": {
            "leaf": {
                "total": leaf_total,
                "healthy": leaf_healthy,
                "diseased": leaf_diseased
            },
            "fruit": {
                "total": fruit_total,
                "healthy": fruit_healthy,
                "diseased": fruit_diseased
            }
        },
        "today_uploads": today_uploads,
        "recent_uploads": recent_results
    }
