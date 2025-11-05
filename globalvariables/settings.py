import os
from threading import Lock
from pathlib import Path
from dotenv import load_dotenv
from typing import Optional

class _SettingsSingleton:
    """Thread-safe Singleton for application settings loaded from .env/environment."""
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

class Settings(_SettingsSingleton):
    def __init__(self, env_path: Optional[str | Path] = None):
        if getattr(self, "_initialized", False):
            return
        # Load .env once
        env_path = Path(env_path) if env_path else Path(__file__).resolve().parents[1] / ".env"
        if env_path.exists():
            load_dotenv(env_path)
        self.MODEL_PATH: Optional[str] = os.environ.get("MODEL_PATH")
        self.MOBILE_DATASET: Optional[str] = os.environ.get("MOBILE_DATASET")
        self.CAR_DATASET: Optional[str] = os.environ.get("CAR_DATASET")
        self.APP_LOG_LEVEL: str = os.environ.get("APP_LOG_LEVEL", "INFO")
        self._initialized = True

    @classmethod
    def get_instance(cls) -> "Settings": #they should get instance with this module
        """Preferred accessor to guarantee singleton semantics."""
        return cls() # return class itself not an instance

# Backwards-compatible alias, e.g. from globalvariables import settings; settings.instance
instance = Settings.get_instance()