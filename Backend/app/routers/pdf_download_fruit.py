# from fastapi import APIRouter, UploadFile, File, HTTPException
# from fastapi.responses import FileResponse
# from app.services.fruit_prediction_service import predict_fruit
# from app.services.disease_service_fruit import get_fruit_disease_details
# from app.services.ai_precaution_service import generate_ai_precautions
# from app.utils.pdf_generator import generate_pdf
# import shutil
# import os
# import uuid

# router = APIRouter(prefix="/pdf", tags=["pdf"])

# TEMP_DIR = "app/temp"
# BG_IMAGE = "app/assets/pdf_bg.jpg"
# os.makedirs(TEMP_DIR, exist_ok=True)


# @router.post("/fruit/")
# async def download_fruit_pdf(file: UploadFile = File(...)):
#     if file.content_type not in ["image/jpeg", "image/png"]:
#         raise HTTPException(status_code=400, detail="Invalid image format")

#     temp_path = os.path.join(TEMP_DIR, f"{uuid.uuid4()}.jpg")

#     with open(temp_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     image_bytes = open(temp_path, "rb").read()
#     result = predict_fruit(image_bytes)

#     details = get_fruit_disease_details(result["disease"])

#     # 🤖 ADD AI PRECAUTIONS (FIX)
#     try:
#         details["ai_precautions"] = generate_ai_precautions(result["disease"])
#     except Exception:
#         details["ai_precautions"] = "AI-generated precautions unavailable."

#     pdf_path = generate_pdf(
#         disease_name=result["disease"],
#         confidence=result["confidence"],
#         image_path=temp_path,
#         details=details,
#         bg_path=BG_IMAGE
#     )

#     return FileResponse(
#         pdf_path,
#         filename=os.path.basename(pdf_path),
#         media_type="application/pdf"
#     )
