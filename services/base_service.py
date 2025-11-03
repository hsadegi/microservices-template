from __future__ import annotations
from abc import ABC, abstractmethod
from threading import Lock
from typing import Generic, TypeVar

from pydantic import BaseModel

InDTO = TypeVar("InDTO", bound=BaseModel)
OutDTO = TypeVar("OutDTO", bound=BaseModel)


class BaseService(ABC, Generic[InDTO, OutDTO]):
    """کلاس انتزاعی استاندارد سرویس.
    - الگوی Singleton برای نمونه سرویس
    - پیاده‌سازی __call__ برای اجرای کار نهایی
    """

    _instance = None
    _lock = Lock()

    def __new__(cls, *args, **kwargs):
        # Prevent direct instantiation; encourage get_instance for clarity.
        return super().__new__(cls)

    @classmethod
    def get_instance(cls) -> "BaseService":
        """ایجاد/دریافت نمونه Singleton به صورت thread-safe."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls.__new__(cls)
                    # Run __init__ once
                    cls._instance.__init__()  # type: ignore
        return cls._instance

    # Optional alias
    instance = get_instance

    def __call__(self, input_dto: InDTO) -> OutDTO:
        """اجرای نهایی سرویس.
        اعتبارسنجی نوع ورودی/خروجی بر عهده Pydantic و پیاده‌سازی سرویس است.
        """
        if not isinstance(input_dto, BaseModel):
            raise TypeError("input_dto must be a Pydantic BaseModel subtype")
        return self._process(input_dto)

    @abstractmethod
    def _process(self, input_dto: InDTO) -> OutDTO:  # pragma: no cover - must be implemented
        """منطق اصلی سرویس توسط کلاس فرزند پیاده‌سازی می‌شود."""
        raise NotImplementedError
