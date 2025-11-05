from __future__ import annotations
import asyncio  # For running the async main
from typing import Optional

from pydantic import BaseModel, Field, validator

from core.dtos import InputDTO, OutputDTO
from services.base_service import BaseService
from globalvariables.settings import Settings
from common.logger import get_logger


class ExampleInput(InputDTO):
    text: str = Field(..., description="Input text")
    repeat: int = Field(1, ge=1, le=10, description="Number of repetitions")

    @validator("text")
    def not_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Text cannot be empty.")
        return v


class ExampleOutput(OutputDTO):
    data: str = Field(..., description="Processed output")


class ExampleService(BaseService[ExampleInput, ExampleOutput]):
    def __init__(self) -> None:
        """
        The class constructor should not be async.
        Heavy model loading operations should be done in a separate async method
        and called on the first call to _process or by a setup() method.
        """
        self.settings = Settings.get_instance()
        self.log = get_logger("example", level=self.settings.APP_LOG_LEVEL)
        # self.model = None # Model is None here

    async def _load_model(self):
        """
        Example of an async method for loading the model.
        This method should be thread-safe if multiple concurrent calls occur.
        """
        # if self.model is None:
        #     self.log.info("Loading model...")
        #     await asyncio.sleep(0.1) # Simulate I/O operation
        #     # self.model = load_my_model(self.settings.MODEL_PATH)
        #     self.log.info("Model loaded.")
        pass

    async def _process(self, input_dto: ExampleInput) -> ExampleOutput:
        """Implementation of the main service logic asynchronously."""
        
        # Ensure model is loaded (if needed)
        # await self._load_model() 

        self.log.debug(f"Processing text='{input_dto.text}' repeat={input_dto.repeat}")
        
        # In a real service, this is where
        # await model.predict_async(...)
        # or await asyncio.to_thread(model.predict, ...)
        # would be called.

        # Since this example's logic is simple, it's run directly.
        result = " ".join([input_dto.text] * input_dto.repeat)
        
        return ExampleOutput(success=True, message="Done", data=result)


async def main():
    """Async main function to test the service."""
    svc = ExampleService.get_instance()
    # Note: The original test text was "سلام دنیا" (Hello World)
    out = await svc(ExampleInput(text="Hello World", repeat=2))
    print(out.json(ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())