from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.db import get_db
from app.models.user import User
from app.models.prediction import Prediction
from app.hashing.jwt_token import get_current_user

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


def admin_only(current_user: User):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access only"
        )


@router.get("/stats")
def admin_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    admin_only(current_user)

    total_users = db.query(User).count()
    total_predictions = db.query(Prediction).count()

    leaf_total = db.query(Prediction).filter(Prediction.image_type == "leaf").count()
    fruit_total = db.query(Prediction).filter(Prediction.image_type == "fruit").count()

    healthy_count = db.query(Prediction).filter(Prediction.status == "healthy").count()
    diseased_count = db.query(Prediction).filter(Prediction.status == "diseased").count()

    leaf_diseased = db.query(Prediction).filter(
        Prediction.image_type == "leaf",
        Prediction.status == "diseased"
    ).count()

    fruit_diseased = db.query(Prediction).filter(
        Prediction.image_type == "fruit",
        Prediction.status == "diseased"
    ).count()

    return {
        "users": total_users,
        "predictions": total_predictions,
        "leaf": {
            "total": leaf_total,
            "diseased": leaf_diseased
        },
        "fruit": {
            "total": fruit_total,
            "diseased": fruit_diseased
        },
        "overall": {
            "healthy": healthy_count,
            "diseased": diseased_count
        }
    }


@router.get("/users")
def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    admin_only(current_user)

    users = db.query(User).order_by(User.created_at.desc()).all()

    return [
        {
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "role": u.role,
            "created_at": u.created_at
        }
        for u in users
    ]




@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    admin_only(current_user)

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role == "admin":
        raise HTTPException(
            status_code=400,
            detail="Admin user cannot be deleted"
        )

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}




@router.get("/predictions/summary")
def prediction_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    admin_only(current_user)

    results = db.query(
        Prediction.image_type,
        Prediction.status,
        func.count(Prediction.id)
    ).group_by(
        Prediction.image_type,
        Prediction.status
    ).all()

    summary = {
        "leaf": {"healthy": 0, "diseased": 0},
        "fruit": {"healthy": 0, "diseased": 0}
    }

    for image_type, status, count in results:
        summary[image_type][status] = count

    return summary
