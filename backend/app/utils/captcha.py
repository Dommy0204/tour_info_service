import random
import string
import base64
from io import BytesIO
from typing import Tuple
from captcha.image import ImageCaptcha
from jose import jwt
from app.core.config import settings
from datetime import datetime, timedelta

image = ImageCaptcha(width=280, height=90)

def generate_captcha() -> Tuple[str, str]:
    """
    Generates a CAPTCHA.
    Returns:
        (image_base64, token)
    """
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    data = image.generate(code)
    
    # Create a signed token containing the code
    expire = datetime.utcnow() + timedelta(minutes=5)
    to_encode = {"code": code, "exp": expire}
    token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    
    # Convert image to base64
    image_base64 = base64.b64encode(data.getvalue()).decode('utf-8')
    
    return image_base64, token

def verify_captcha(captcha_token: str, captcha_answer: str) -> bool:
    try:
        payload = jwt.decode(captcha_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        code = payload.get("code")
        if not code:
            return False
        return code.lower() == captcha_answer.lower()
    except Exception:
        return False

