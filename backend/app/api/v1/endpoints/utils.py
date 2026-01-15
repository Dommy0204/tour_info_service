from fastapi import APIRouter
from app.utils.captcha import generate_captcha
from pydantic import BaseModel

router = APIRouter()

class CaptchaResponse(BaseModel):
    image_base64: str
    captcha_token: str

@router.get("/captcha", response_model=CaptchaResponse)
def get_captcha():
    """
    Get a new CAPTCHA image (base64) and token.
    """
    img, token = generate_captcha()
    return {"image_base64": img, "captcha_token": token}

