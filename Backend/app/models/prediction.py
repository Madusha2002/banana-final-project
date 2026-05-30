from sqlalchemy import Column, Integer, String, Float, ForeignKey, TIMESTAMP, Text, func
from app.database.db import Base

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    image_type = Column(String(10))   
    disease = Column(String(100))
    confidence = Column(Float)
    description = Column(Text)
    image_path = Column(String(255))   
    status = Column(String(20))        
    pdf_url = Column(String(255))
    created_at = Column(TIMESTAMP, server_default=func.now())
