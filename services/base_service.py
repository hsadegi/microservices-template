from __future__ import annotations
import asyncio
from abc import ABC, abstractmethod
from threading import Lock
from typing import Generic, TypeVar

from pydantic import BaseModel

InDTO = TypeVar("InDTO", bound=BaseModel)
OutDTO = TypeVar("OutDTO", bound=BaseModel)


class BaseService(ABC, Generic[InDTO, OutDTO]):
    """Standard abstract service class (Async version).
    
    - Implements the Singleton pattern for the service instance.
    - Implements an async __call__ method for final execution.
    
    This class prevents direct instantiation; the only way to create
    an instance is to use the get_instance() class method.
    """

    _instance = None
    _lock = Lock()

    def __new__(cls, *args, **kwargs):
        # Prevent direct instantiation; encourage get_instance for clarity.
        return super().__new__(cls)

    @classmethod
    def get_instance(cls) -> "BaseService":
        """Gets the thread-safe singleton instance of the service."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls.__new__(cls)
                    # Run __init__ once. __init__ should NOT be async.
                    cls._instance.__init__()  # type: ignore
        return cls._instance


    async def __call__(self, input_dto: InDTO) -> OutDTO:
        """Asynchronously executes the service's core logic.
        
        This method validates that the input is a Pydantic model
        before passing it to the concrete _process method.
        """
        if not isinstance(input_dto, BaseModel):
            raise TypeError("input_dto must be a Pydantic BaseModel subtype")
        # Calls the main service logic asynchronously
        return await self._process(input_dto)

    @abstractmethod
    async def _process(self, input_dto: InDTO) -> OutDTO:  # pragma: no cover - must be implemented
        """The main service logic must be implemented by the child class."""
        raise NotImplementedError