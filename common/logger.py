import logging

RESET = "\033[0m"
LIGHT_CYAN = "\033[1;36m"
WHITE = "\033[38;5;15m"
GRAY = "\033[90m"
LIGHT_GREEN = "\033[1;32m"
GREEN = "\033[32m"
LIGHT_YELLOW = "\033[1;33m"
YELLOW = "\033[33m"
LIGHT_RED = "\033[1;31m"
RED = "\033[31m"
BACKGROUND_RED = "\033[1;41m"
MAGENTA = "\033[35m"

COLOR_CONFIG = {
    logging.DEBUG: {"level": LIGHT_CYAN, "time": MAGENTA, "message": WHITE},
    logging.INFO: {"level": LIGHT_GREEN, "time": MAGENTA, "message": WHITE},
    logging.WARNING: {"level": LIGHT_YELLOW, "time": MAGENTA, "message": WHITE},
    logging.ERROR: {"level": LIGHT_RED, "time": MAGENTA, "message": WHITE},
    logging.CRITICAL: {"level": BACKGROUND_RED, "time": MAGENTA, "message": WHITE},
}


class MultiColorFormatter(logging.Formatter):
    def format(self, record):
        colors = COLOR_CONFIG.get(record.levelno, {"level": "", "time": "", "message": ""})
        level_name = f"{colors['level']}[{record.levelname}]{RESET}"
        time = f"{colors['time']}[{self.formatTime(record, self.datefmt)}]{RESET}"
        message = f"{colors['message']}{record.getMessage()}{RESET}"
        return f"{level_name} {time} {message}"


def get_logger(name: str = "app", level: int | str = logging.DEBUG) -> logging.Logger:
    """Create/retrieve a configured console logger.

    Args:
        name: logger name
        level: logging level (int or string like 'INFO')
    """
    logger = logging.getLogger(name)
    if isinstance(level, str):
        level = getattr(logging, level.upper(), logging.DEBUG)
    if logger.handlers:
        logger.setLevel(level)
        return logger

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(MultiColorFormatter(datefmt="%Y/%m/%d %H:%M:%S"))

    logger.setLevel(level)
    logger.addHandler(console_handler)
    logger.propagate = False

    # Quiet noisy libs but keep formatting unified
    for lib_name in ["uvicorn", "uvicorn.error", "uvicorn.access", "fastapi"]:
        lib_log = logging.getLogger(lib_name)
        lib_log.handlers = []
        lib_log.setLevel(logging.INFO)
        lib_log.addHandler(console_handler)
        lib_log.propagate = False

    return logger
