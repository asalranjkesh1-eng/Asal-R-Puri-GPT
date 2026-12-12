
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, field_validator
from services.ai_service import generate_response

# مسیر چت
router = APIRouter()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)

    @field_validator("message")
    @classmethod
    def validate_message(cls, value):
        if not value.strip():
            raise ValueError("پیام نمی‌تواند خالی باشد")

        return value


# مسیر دریافت پیام با متد POST
@router.post("/chat")
def chat(request: ChatRequest):
    try:
        response = generate_response(request.message)

        return {
            "response": response
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="خطایی در پردازش پیام رخ داده است"
        )
