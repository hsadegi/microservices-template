from __future__ import annotations
from typing import Optional

from pydantic import BaseModel, Field, validator

from core.dtos import InputDTO, OutputDTO
from services.base_service import BaseService
from globalvariables.settings import Settings
from common.logger import get_logger


class ExampleInput(InputDTO):
    text: str = Field(..., description="متن ورودی")
    repeat: int = Field(1, ge=1, le=10, description="تعداد تکرار")

    @validator("text")
    def not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("متن نمی‌تواند خالی باشد.")
        return v


class ExampleOutput(OutputDTO):
    data: str = Field(..., description="خروجی پردازش‌شده")


class ExampleService(BaseService[ExampleInput, ExampleOutput]):
    def __init__(self) -> None:
        self.settings = Settings.get_instance()
        self.log = get_logger("example", level=self.settings.APP_LOG_LEVEL)

    def _process(self, input_dto: ExampleInput) -> ExampleOutput:
        self.log.debug(f"Processing text='{input_dto.text}' repeat={input_dto.repeat}")
        result = " ".join([input_dto.text] * input_dto.repeat)
        return ExampleOutput(success=True, message="Done", data=result)


def main():
    svc = ExampleService.get_instance()
    out = svc(ExampleInput(text="سلام دنیا", repeat=2))
    print(out.json(ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
