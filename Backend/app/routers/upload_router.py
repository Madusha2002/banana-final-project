# from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
# from sqlalchemy.orm import Session
# from PIL import Image
# import io, os

# from reportlab.lib.pagesizes import A4
# from reportlab.platypus import (
#     SimpleDocTemplate,
#     Paragraph,
#     Spacer,
#     ListFlowable,
#     ListItem
# )
# from reportlab.lib.styles import getSampleStyleSheet

# from app.services.prediction_service import predict_disease
# from app.services.disease_service import get_disease_details
# from app.services.ai_precaution_service import generate_ai_precautions
# from app.database.db import SessionLocal
# from app.models.prediction import Prediction
# from app.hashing.jwt_token import get_current_user

# router = APIRouter(prefix="/uploadfile", tags=["upload"])

# UPLOAD_IMAGE_DIR = "app/uploads/images"
# UPLOAD_PDF_DIR = "app/uploads/pdfs"

# os.makedirs(UPLOAD_IMAGE_DIR, exist_ok=True)
# os.makedirs(UPLOAD_PDF_DIR, exist_ok=True)

# # ===============================
# # DB Dependency
# # ===============================
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # ===============================
# # SAFE LIST RENDER (prevents 500)
# # ===============================
# def safe_list(items, styles):
#     if not items:
#         return Paragraph("No data available.", styles["Normal"])
#     return ListFlowable(
#         [ListItem(Paragraph(item, styles["Normal"])) for item in items],
#         bulletType="bullet"
#     )

# # ===============================
# # LEAF UPLOAD + PDF ENDPOINT
# # ===============================
# @router.post("/leaf/pdf")
# async def upload_leaf_with_pdf(
#     file: UploadFile = File(...),
#     current_user=Depends(get_current_user),
#     db: Session = Depends(get_db)
# ):
#     # Validate image
#     if file.content_type not in ["image/jpeg", "image/png"]:
#         raise HTTPException(status_code=400, detail="Invalid image type")

#     # Read & save image
#     image_bytes = await file.read()
#     img = Image.open(io.BytesIO(image_bytes)).convert("RGB")

#     image_name = f"leaf_{current_user.id}_{file.filename}"
#     image_path = os.path.join(UPLOAD_IMAGE_DIR, image_name)
#     img.save(image_path)

#     # Prediction
#     result = predict_disease(image_bytes)
#     details = get_disease_details(result["disease"])
#     ai_text = generate_ai_precautions(result["disease"])

#     # Save prediction to DB
#     prediction = Prediction(
#         user_id=current_user.id,
#         image_type="leaf",
#         disease=result["disease"],
#         confidence=float(result["confidence"]),
#         description=details["description"],
#         image_path=image_path
#     )
#     db.add(prediction)
#     db.commit()
#     db.refresh(prediction)

#     # ===============================
#     # PDF GENERATION
#     # ===============================
#     pdf_name = f"leaf_precaution_{prediction.id}.pdf"
#     pdf_path = os.path.join(UPLOAD_PDF_DIR, pdf_name)

#     styles = getSampleStyleSheet()
#     doc = SimpleDocTemplate(pdf_path, pagesize=A4)

#     elements = [
#         Paragraph("Banana Leaf Disease Report", styles["Title"]),
#         Spacer(1, 12),

#         Paragraph(f"<b>Disease:</b> {result['disease']}", styles["Normal"]),
#         Paragraph(
#             f"<b>Confidence:</b> {round(float(result['confidence']), 2)}%",
#             styles["Normal"]
#         ),
#         Spacer(1, 12),

#         Paragraph("<b>Description</b>", styles["Heading2"]),
#         Paragraph(details["description"], styles["Normal"]),
#         Spacer(1, 12),

#         Paragraph("<b>Natural Remedies</b>", styles["Heading2"]),
#         safe_list(details.get("natural_remedies"), styles),
#         Spacer(1, 12),

#         Paragraph("<b>Chemical Treatments</b>", styles["Heading2"]),
#         safe_list(details.get("chemical_treatment"), styles),
#         Spacer(1, 12),

#         Paragraph("<b>Prevention Tips</b>", styles["Heading2"]),
#         safe_list(details.get("prevention_tips"), styles),
#         Spacer(1, 12),

#        Paragraph("<b>AI Generated Precautions</b>", styles["Heading2"]),
#        safe_list(ai_text, styles)

#     ]

#     doc.build(elements)

#     # ===============================
#     # RESPONSE
#     # ===============================
#     return {
#         "disease": result["disease"],
#         "confidence": round(float(result["confidence"]), 2),
#         "description": details["description"],
#         "natural_remedies": details["natural_remedies"],
#         "chemical_treatment": details["chemical_treatment"],
#         "prevention_tips": details["prevention_tips"],
#         "ai_precautions": ai_text,
#         "pdf_url": f"/uploads/pdfs/{pdf_name}"
#     }
