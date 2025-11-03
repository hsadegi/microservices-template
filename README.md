# AI Service Template

این اسکلت پروژه بر اساس مستند «استاندارد طراحی و پیاده‌سازی فایل service.py» و توصیه‌های مدیریت ورودی/خروجی، لاگینگ و پیکربندی تهیه شده است.

## ساختار پوشه‌ها

```
ai_service_template/
├── .env                         # مقادیر محیطی (نمونه در پایین)
├── README.md
├── common/
│   └── logger.py                # لاگر رنگی سطح کنسول
├── core/
│   └── dtos.py                  # DTOهای پایه (ورودی/خروجی) با Pydantic
├── globalvariables/
│   └── settings.py              # کلاس Singleton برای پیکربندی
├── services/
│   ├── base_service.py          # کلاس انتزاعی استاندارد سرویس
│   └── example_service.py       # یک سرویس نمونه
└── tests/
    └── test_example_service.py  # تست ساده نمونه
```

## نمونه `.env`
```
# مسیرهای نمونه - مطابق نیاز خود تنظیم کنید
MODEL_PATH=./Models/yoloe-11l-seg.pt
MOBILE_DATASET=./Data/mobile_dataset.csv
CAR_DATASET=./Data/car_dataset.csv
APP_LOG_LEVEL=DEBUG
```

## اجرای سریع سرویس نمونه
```bash
python -m services.example_service
```
