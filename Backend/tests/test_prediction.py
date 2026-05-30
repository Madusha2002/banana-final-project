import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app.main import app
from app.hashing.jwt_token import get_current_user


def override_get_current_user():
    class User:
        id = 1
    return User()

app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

def test_fruit_prediction():

    image_path = "tests/images/banana.jpg"

    with open(image_path, "rb") as img:
        response = client.post(
            "/uploadfile/fruit/",
            files={"file": ("banana.jpg", img, "image/jpeg")}
        )

    
    assert response.status_code == 200

  
    data = response.json()

    
    assert "disease" in data
    assert "confidence" in data