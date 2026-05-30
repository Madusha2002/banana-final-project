from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os

load_dotenv()

from app.routers import (
    img_upload_leaf,
    img_upload_fruit,
    auth_routes,
    contact,
    dashboard,
    history,
    user,
    admin,
    
)

app = FastAPI(title="Banana Leaf & Fruit Disease Detection System")


os.makedirs("app/uploads/images", exist_ok=True)
os.makedirs("app/uploads/reports", exist_ok=True)  



app.mount(
    "/uploads",
    StaticFiles(directory="app/uploads"),
    name="uploads"
)

# CORS CONFIGURATION

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_routes.router)
app.include_router(img_upload_leaf.router)
app.include_router(img_upload_fruit.router)
app.include_router(contact.router)
app.include_router(dashboard.router)
app.include_router(history.router)
app.include_router(user.router)
app.include_router(admin.router)



@app.get("/")
def root():
    return {
        "status": "Banana AI API running 🚀",
        "uploads": {
            "images": "/uploads/images/",
            "reports": "/uploads/reports/"
        }
    }
