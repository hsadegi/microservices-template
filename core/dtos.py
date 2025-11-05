from pydantic import BaseModel, Field
from typing import Any, Optional


class BaseDTO(BaseModel):

    class Meta:
        abstract = True

    def __str__(self):
        return "self.__class__"


class InputDTO(BaseDTO):
    """DTO پایه برای ورودی سرویس‌ها.  
    می‌توانید در هر سرویس از کلاس فرزند این مدل استفاده کنید.
    """

    pass


class OutputDTO(BaseDTO):
    """DTO پایه برای خروجی سرویس‌ها."""

    success: bool = Field(default=True, description="آیا عملیات موفق بود؟")
    message: Optional[str] = Field(default=None, description="پیام تکمیلی")
    data: Optional[Any] = Field(default=None, description="خروجی اختیاری/جزئیات")



from pydantic import BaseModel, Field
from typing import Any, Optional


# region کلاس‌های پایه DTO
class BaseDTO(BaseModel):
    """کلاس پایه برای تمام DTOها (Data Transfer Objects).

    این کلاس به عنوان والد برای سایر DTOها عمل می‌کند و شامل
    پیکربندی‌های مشترک و متدهای پایه است.

    Attributes:
        Meta (class): پیکربندی داخلی Pydantic (abstract=True).
    """

    class Meta:
        """پیکربندی متا."""
        abstract = True

    def __str__(self) -> str:
        """
        یک نمایش JSON خوانا از داده‌های مدل را برمی‌گرداند.

        Returns:
            str: رشته JSON با فرمت خوانا و تورفتگی.
        """
        # بهبود __str__: به جای یک رشته ثابت،
        # یک خروجی JSON خوانا از خود آبجکت برمی‌گردانیم.
        # این برای لاگ‌گیری و دیباگ بسیار مفید است.
        return self.model_dump_json(indent=2)

# endregion


# region DTOهای ورودی و خروجی
class InputDTO(BaseDTO):
    """DTO پایه برای ورودی سرویس‌ها.

    می‌توانید در هر سرویس از کلاس فرزند این مدل استفاده کنید.
    این کلاس در حال حاضر فیلد اضافه‌ای ندارد اما برای حفظ ساختار استفاده می‌شود.
    """
    pass


class OutputDTO(BaseDTO):
    """DTO پایه استاندارد برای خروجی سرویس‌ها.

    این کلاس یک ساختار پاسخ مشترک برای APIها یا سرویس‌ها فراهم می‌کند.

    Attributes:
        success (bool): نشان می‌دهد که آیا عملیات موفقیت‌آمیز بوده است.
            پیش‌فرض True است.
        message (Optional[str]): یک پیام توصیفی در مورد نتیجه عملیات.
            (مثلاً پیام خطا یا موفقیت)
        data (Optional[Any]): داده‌های اصلی که توسط سرویس برگردانده می‌شوند.
            (مثلاً یک آبجکت، لیست یا ...)
    """

    success: bool = Field(default=True, description="آیا عملیات موفق بود؟")
    message: Optional[str] = Field(default=None, description="پیام تکمیلی")
    data: Optional[Any] = Field(default=None, description="خروجی اختیاری/جزئیات")

# endregion


# --- مثال استفاده برای نمایش __str__ جدید ---
if __name__ == "__main__":
    
    print("--- مثال OutputDTO موفق ---")
    # یک خروجی موفق با داده
    success_output = OutputDTO(
        success=True, 
        data={"user_id": 123, "status": "created"}
    )
    # اینجا متد __str__ به طور خودکار فراخوانی می‌شود
    print(success_output)

    print("\n--- مثال OutputDTO ناموفق ---")
    # یک خروجی ناموفق با پیام خطا
    fail_output = OutputDTO(success=False, message="کاربر با شناسه مورد نظر یافت نشد.")
    print(fail_output)

    print("\n--- مثال InputDTO (با ارث‌بری) ---")
    # یک کلاس فرزند از InputDTO
    class CreateUserInput(InputDTO):
        username: str
        email: str

    my_input = CreateUserInput(username="test_user", email="test@example.com")
    print(my_input)