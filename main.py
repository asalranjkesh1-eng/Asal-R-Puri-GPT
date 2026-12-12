
from fastapi import FastAPI
from routes.chat import router

app = FastAPI(
    title="دستیار هوشمند Puri GPT",
    description="سامانه پشتیبانی و پاسخ‌گویی فارسی",
    version="1.0.0",
)

app.include_router(router, prefix="/api")


@app.get("/")
def home():
    return {
        "message": "بک‌اند Puri GPT با موفقیت فعال شد",
        "status": "فعال"
    }
