from pydantic import BaseModel, Field
from typing import Any, Optional


class InputDTO(BaseModel):
    """DTO پایه برای ورودی سرویس‌ها.
    می‌توانید در هر سرویس از کلاس فرزند این مدل استفاده کنید.
    """
    pass


class OutputDTO(BaseModel):
    """DTO پایه برای خروجی سرویس‌ها."""
    success: bool = Field(default=True, description="آیا عملیات موفق بود؟")
    message: Optional[str] = Field(default=None, description="پیام تکمیلی")
    data: Optional[Any] = Field(default=None, description="خروجی اختیاری/جزئیات")
